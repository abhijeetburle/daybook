#!/usr/bin/env python3
"""Builds and signs the two iPhone shortcuts. Contains no personal data: the iPhone
asks for your Web App URL and access key when you add each one.

    python3 shortcuts/build_shortcuts.py
"""
import plistlib, subprocess, sys, tempfile, uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
ISO = "yyyy-MM-dd'T'HH:mm:ssXXXXX"
OBJ = "\ufffc"

new_id = lambda: str(uuid.uuid4()).upper()
attach = lambda ref: {"Value": ref, "WFSerializationType": "WFTextTokenAttachment"}
var = lambda name, *agg: {"Type": "Variable", "VariableName": name, **({"Aggrandizements": list(agg)} if agg else {})}
prop = lambda name: {"Type": "WFPropertyVariableAggrandizement", "PropertyName": name}
iso = {"Type": "WFDateFormatVariableAggrandizement", "WFDateFormat": ISO, "WFDateFormatStyle": "Custom"}


def out(uid, name, *agg):
    return {"Type": "ActionOutput", "OutputUUID": uid, "OutputName": name, **({"Aggrandizements": list(agg)} if agg else {})}


def text(*parts):
    s, at = "", {}
    for p in parts:
        if isinstance(p, dict):
            at[f"{{{len(s)}, 1}}"] = p
            s += OBJ
        else:
            s += p
    return {"Value": {"string": s, **({"attachmentsByRange": at} if at else {})}, "WFSerializationType": "WFTextTokenString"}


class Shortcut:
    def __init__(self, name):
        self.name, self.actions, self.questions = name, [], []

    def add(self, action, **params):
        uid = new_id()
        full = action if action.startswith("com.") else "is.workflow.actions." + action
        self.actions.append({"WFWorkflowActionIdentifier": full, "WFWorkflowActionParameters": {"UUID": uid, **params}})
        return uid

    def comment(self, s):
        self.add("comment", WFCommentActionText=s)

    def ask(self, question):
        uid = self.add("gettext", WFTextActionText=text(""))
        self.questions.append({"ActionIndex": len(self.actions) - 1, "Category": "Parameter", "DefaultValue": "",
                               "ParameterKey": "WFTextActionText", "Text": question})
        return out(uid, "Text")

    def start(self):
        self.url = self.ask("Paste your Apps Script Web App URL (ends in /exec)")
        self.key = self.ask("Enter the access key you set as KEY in Code.gs")

    def lines(self, ref):
        return out(self.add("text.combine", WFTextSeparator="New Lines", text=attach(ref)), "Combined Text")

    def find(self, kind, days, limit):
        rows = [
            {"Bounded": True, "Operator": 4, "Property": "Type", "Removable": False,
             "Values": {"Enumeration": {"Value": kind, "WFSerializationType": "WFStringSubstitutableState"}}},
            {"Bounded": True, "Operator": 1001, "Property": "Start Date", "Removable": True,  # is in the last N days
             "Values": {"Number": str(days), "Unit": 16}},
        ]
        return self.add("filter.health.quantity",
                        WFContentItemFilter=predicate(rows), WFContentItemSortProperty="Start Date",
                        WFContentItemSortOrder="Latest First", WFContentItemLimitEnabled=True, WFContentItemLimitNumber=limit)

    def send(self, fields):
        """POST one kind of data, and stop with a message if Drive didn't take it."""
        items = [{"WFItemType": 0, "WFKey": text(k), "WFValue": text(*v) if isinstance(v, tuple) else text(v)}
                 for k, v in {"what": "health", "key": self.key, **fields}.items()]
        got = self.add("downloadurl", WFURL=text(self.url), WFHTTPMethod="POST", WFHTTPBodyType="JSON",
                       WFJSONValues={"Value": {"WFDictionaryFieldValueItems": items}, "WFSerializationType": "WFDictionaryFieldValue"})
        answer = out(self.add("gettext", WFTextActionText=text(out(got, "Contents of URL"))), "Text")
        group = new_id()
        self.add("conditional", GroupingIdentifier=group, WFControlFlowMode=0, WFCondition=999,  # does not contain
                 WFConditionalActionString='"ok":true', WFInput={"Type": "Variable", "Variable": attach(answer)})
        self.notify("Daybook didn't save your health data", "Check the URL and access key in this shortcut.")
        self.add("exit")
        self.add("conditional", GroupingIdentifier=group, WFControlFlowMode=2)

    def notify(self, title, body):
        self.add("notification", WFNotificationActionTitle=title, WFNotificationActionBody=text(body), WFNotificationActionSound=False)

    def save(self):
        plist = {"WFWorkflowActions": self.actions, "WFWorkflowImportQuestions": self.questions,
                 "WFWorkflowClientVersion": "2700.0.4", "WFWorkflowMinimumClientVersion": 900,
                 "WFWorkflowMinimumClientVersionString": "900", "WFWorkflowHasOutputFallback": False,
                 "WFWorkflowHasShortcutInputVariables": False, "WFWorkflowInputContentItemClasses": [],
                 "WFWorkflowOutputContentItemClasses": [], "WFWorkflowTypes": [], "WFQuickActionSurfaces": [],
                 "WFWorkflowIcon": {"WFWorkflowIconGlyphNumber": 59511, "WFWorkflowIconStartColor": 431817727}}
        target = HERE / f"{self.name}.shortcut"
        with tempfile.TemporaryDirectory() as tmp:
            raw = Path(tmp) / target.name
            raw.write_bytes(plistlib.dumps(plist, fmt=plistlib.FMT_BINARY))
            done = None
            for _ in range(3):  # Apple's signing service sometimes fails once
                done = subprocess.run(["shortcuts", "sign", "--mode", "anyone", "--input", str(raw), "--output", str(target)],
                                      capture_output=True, text=True)
                if done.returncode == 0 and target.exists():
                    print("Signed", target.name)
                    return
        sys.exit(f"Could not sign {target.name}: {done.stderr[:400]}")


def predicate(rows):
    return {"Value": {"WFActionParameterFilterPrefix": 1, "WFActionParameterFilterTemplates": rows,
                      "WFContentPredicateBoundedDate": False}, "WFSerializationType": "WFContentPredicateTableTemplate"}


def health():
    s = Shortcut("Daybook Health")
    s.comment("Sends steps, sleep and weight from Apple Health to your own Google Drive, for Daybook.\n\n"
              "It looks back a few days, so a missed morning fixes itself. If Apple Health has none of one kind, "
              "the shortcut stops there. If you never record weight, delete the Weight part at the end.")
    s.start()
    # (type sent, name in Health, days to look back, most samples, has unit and source)
    for kind, label, days, limit, extra in (("steps", "Steps", 7, 400, True), ("sleep", "Sleep", 14, 200, False),
                                            ("weight", "Weight", 3650, 10, True)):
        s.comment(label)
        found = s.find(label, days, limit)
        col = lambda *agg: (s.lines(out(found, "Health Samples", *agg)),)
        fields = {"type": kind, "start": col(prop("Start Date"), iso), "end": col(prop("End Date"), iso), "value": col(prop("Value"))}
        if extra:
            fields |= {"unit": col(prop("Unit")), "source": col(prop("Source"))}
        s.send(fields)
    s.notify("Health data saved", "Steps, sleep and weight will show in Daybook.")
    return s


def workouts():
    s = Shortcut("Daybook Workouts")
    s.comment("Sends your 20 newest workouts to your own Google Drive, for Daybook.\n\n"
              "Shortcuts can't read workouts by itself. This needs the free Actions app by Sindre Sorhus.")
    s.start()
    app = {"TeamIdentifier": "YG56YK5RN5", "BundleIdentifier": "com.sindresorhus.Actions", "Name": "Actions",
           "AppIntentIdentifier": "WorkoutAppEntity", "ActionRequiresAppInstallation": True}
    found = s.add("com.sindresorhus.Actions.WorkoutAppEntity", AppIntentDescriptor=app, WFContentItemInputParameter="Library",
                  WFContentItemFilter=predicate([]), WFContentItemLimitEnabled=True, WFContentItemLimitNumber=20)
    group = new_id()
    s.add("repeat.each", GroupingIdentifier=group, WFControlFlowMode=0, WFInput=attach(out(found, "Workouts")))
    field = lambda n: {**prop(n), "PropertyUserInfo": {"WFLinkEntityContentPropertyUserInfoPropertyIdentifier": n}}
    s.add("gettext", WFTextActionText=text(var("Repeat Item", field("startDate"), iso), "\t", var("Repeat Item", field("endDate"), iso),
                                           "\t", var("Repeat Item", field("workoutType")), "\t", var("Repeat Item", field("sourceName"))))
    end = s.add("repeat.each", GroupingIdentifier=group, WFControlFlowMode=2)
    s.send({"type": "workouts", "rows": (s.lines(out(end, "Repeat Results")),)})
    s.notify("Workouts saved", "They will show in Daybook.")
    return s


if __name__ == "__main__":
    health().save()
    workouts().save()
