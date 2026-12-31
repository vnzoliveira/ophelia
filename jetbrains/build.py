#!/usr/bin/env python3
"""Builds the JetBrains plugin from palette/ophelia.json. Needs only python3.

    python3 jetbrains/build.py    writes themes/ and ophelia-jetbrains-<version>.jar
"""
import json
import re
import zipfile
from pathlib import Path
from xml.sax.saxutils import quoteattr

HERE = Path(__file__).resolve().parent
PALETTE = json.loads((HERE.parent / "palette/ophelia.json").read_text())
VARIANTS = {"midnight": ("Ophelia Midnight", True), "matinee": ("Ophelia Matinee", False)}


def mix(a, b, t):
    """The colour t of the way from a to b."""
    x, y = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return "#" + "".join(f"{round(p + (q - p) * t):02x}" for p, q in zip(x, y))


def ramp(stops, t):
    """Reads a colour off a list of (position, colour) stops."""
    for (p, a), (q, b) in zip(stops, stops[1:]):
        if t <= q:
            return mix(a, b, (t - p) / (q - p))
    return stops[-1][1]


def theme(variant):
    p = PALETTE[variant]
    name, dark = VARIANTS[variant]
    on_accent = p["stage"]
    tint = lambda c, t: mix(p["set"], p[c], t)

    # The IDE's own numbered colours, from darkest to lightest. The named
    # colours below do most of the work; these catch what still uses numbers.
    if dark:
        grey = [(0, p["stage"]), (.08, p["set"]), (.2, p["drape"]), (.33, p["seam"]),
                (.52, p["hush"]), (.68, p["aside"]), (.85, p["verse"]), (1, p["lead"])]
        hue = lambda c: [(0, tint(c, .08)), (.3, tint(c, .3)), (.5, p[c]), (.7, p[c]), (1, mix(p[c], p["lead"], .7))]
    else:
        grey = [(0, p["lead"]), (.2, p["verse"]), (.36, p["aside"]), (.46, p["hush"]),
                (.75, p["seam"]), (.88, p["drape"]), (.96, p["set"]), (1, p["stage"])]
        hue = lambda c: [(0, mix(p[c], p["lead"], .7)), (.3, p[c]), (.5, p[c]), (.75, tint(c, .3)), (1, tint(c, .05))]
    families = {"gray": grey, "blue": hue("bluebell"), "green": hue("clover"), "red": hue("poppy"),
                "yellow": hue("daisy"), "orange": hue("blush"), "purple": hue("peony"), "teal": hue("frost")}
    colors = dict(p)
    for family, stops in families.items():
        for n in range(1, 17):
            colors[f"{family}-{n * 10}"] = ramp(stops, (n - 1) / 15)
        for n in range(1, 15):
            colors[f"{family.capitalize()}{n}"] = ramp(stops, (n - 1) / 13)

    colors |= {
        "transparent": p["stage"] + "00",
        "text-default": "verse", "text-muted": "aside", "text-secondary": "hush",
        "text-disabled": mix(p["seam"], p["hush"], .5),
        "text-over-accent": on_accent, "text-over-accent-inverted": "lead",
        "text-link": "bluebell", "text-error": "poppy", "text-warning": "daisy", "text-success": "clover",
        "editor-text": "verse",
        "layer-0-bg": "set", "layer-0-border": "seam", "layer-0-bg-inline": "drape", "layer-0-border-inline": "seam",
        "layer-1-bg": "drape", "layer-1-border": "seam", "layer-1-bg-inline": "set", "layer-1-border-inline": "seam",
        "layer-2-bg": "drape", "layer-2-border": "seam", "layer-2-bg-inline": "set", "layer-2-border-inline": "seam",
        "accent-neutral-bg": "hush",
        "container-dialog-bg": "set", "container-dialog-bg-inline": "drape", "container-dialog-border": "seam",
        "container-popup-bg": "drape", "container-popup-bg-inline": "set",
        "container-popup-border": "seam", "container-popup-border-inline": "seam",
        "container-popup-border-windows": "seam",
        "container-editor-bg": "set", "container-editor-bg-inline": "drape",
        "container-editor-border": "seam", "container-editor-border-inline": "seam", "container-editor-border-alt": "seam",
        "container-tool-window-bg": "set", "container-tool-window-bg-inline": "drape",
        "container-tool-window-bg-alt": "stage",
        "container-tool-window-border": "seam", "container-tool-window-border-inline": "seam",
        "container-main-window-bg": "stage", "container-main-window-bg-alt": "drape", "container-main-window-border": "seam",
        # newer names for the "alt" colours above
        "editor-border-alt": "seam", "tool-window-bg-alt": "stage", "main-window-bg-alt": "drape",
        "control-bg": "drape", "control-bg-disabled": "set", "control-bg-raised": "drape",
        "control-border": mix(p["seam"], p["hush"], .35), "control-border-disabled": "seam",
        "control-border-raised": "hush",
        "control-bg-small": "seam", "control-bg-small-disabled": "drape", "control-border-small": "hush",
        "control-border-over-accent": on_accent + "55",
        "toolbar-selected-bg": "seam", "toolbar-selected-bg-hovered": mix(p["seam"], p["hush"], .25),
        "toolbar-run-bg-hovered": tint("clover", .85), "toolbar-stop-bg-hovered": tint("poppy", .85),
        "feedback-bg": "drape", "feedback-border": "seam", "feedback-bg-inline": "set",
        "selection-bg-active": "seam", "selection-bg-active-muted": mix(p["drape"], p["seam"], .5),
        "selection-bg-inactive": "drape",
        "tab-selected-bg-active": "drape", "tab-selected-bg-inactive": "drape",
        "tab-selected-border-active": "peony", "tab-selected-border-inactive": "seam",
        "tab-file-color-mask-bg": p["set"] + "80",
        "got-it-bg": "drape", "got-it-border": "peony", "got-it-text-link": "bluebell", "got-it-text-step": "hush",
        "got-it-shortcut-bg": "seam", "got-it-code-border": "seam", "got-it-contrast-button-bg": "peony",
        "toggle-off-bg": "set", "toggle-button-bg": "hush", "toggle-border": "hush",
        "editor-floating-toolbar-bg": "drape", "popup-completion-match-text": "peony",
        "presentation-assistant-bg": "drape", "search-match-bg": tint("daisy", .35),
        "tree-indent-guide-border": "seam",
        "icon-default-stroke": "aside", "icon-over-accent": on_accent, "icon-green-stroke": "clover",
        "grad-hor-left": p["stage"] + "33", "grad-hor-right": p["stage"] + "4d",
        "grad-ver-top": p["stage"] + "1a", "grad-ver-bottom": p["stage"] + "80",
    }
    for role, c in {"brand": "peony", "error": "poppy", "warning": "daisy", "success": "clover"}.items():
        colors |= {f"accent-{role}-bg": c, f"accent-{role}-border": c,
                   f"accent-{role}-bg-secondary": tint(c, .15), f"accent-{role}-border-secondary": tint(c, .5)}
        if role != "brand":
            colors[f"control-{role}-border-secondary"] = tint(c, .5)
    # The toolbar's per-project tints, kept soft
    grads = {"g1-amber": "daisy", "g2-rust": "blush", "g3-olive": "clover", "g4-sky": "bluebell", "g5-cobalt": "bluebell",
             "g6-plum": "peony", "g7-violet": "peony", "g8-ocean": "frost", "g9-grass": "clover"}
    for g, c in grads.items():
        soft = mix(p["stage"], p[c], .25)
        colors |= {f"grad-{g}-a1": soft + "ff", f"grad-{g}-a1-transparent": soft + "00",
                   f"grad-{g}-a1-secondary": mix(p["stage"], p[c], .1), f"grad-{g}-a2": mix(p["stage"], p[c], .12),
                   f"grad-{g}-bg": mix(p["stage"], p[c], .06)}

    label = lambda c: {"foreground": c, "background": tint(c, .12), "borderColor": tint(c, .5),
                       "hoverForeground": c, "hoverBackground": tint(c, .22), "hoverBorderColor": c}
    ui = {
        "Island.borderColor": "seam",
        "Debugger.Variables": {
            "valueForeground": "blush", "collectingDataForeground": "hush", "evaluatingExpressionForeground": "hush",
            "changedValueForeground": "bluebell", "modifyingValueForeground": "bluebell", "typeForeground": "hush"},
        "FileColor": {k: tint(c, .12) for k, c in {
            "Yellow": "daisy", "Green": "clover", "Orange": "blush", "Rose": "poppy",
            "Violet": "peony", "Blue": "bluebell"}.items()} | {"Gray": "drape"},
        "DragAndDrop.rowBackground": p["peony"] + "26",
        "Editor.ToolTip.selectionBackground": "seam",
        "List.Tag": {"background": "seam", "foreground": "verse"},
        "MemoryIndicator": {"allocatedBackground": "drape", "usedBackground": "seam"},
        "Review": {"Branch.Background": "drape", "Branch.Background.Hover": "seam",
                   "State.Background": "seam", "State.Foreground": "verse", "ChatItem.Hover": p["hush"] + "22"},
        "ScrollBar": {k: p["hush"] + a for k, a in {
            "thumbColor": "59", "thumbBorderColor": "00", "hoverThumbColor": "99", "hoverThumbBorderColor": "00",
            "Transparent.thumbColor": "59", "Transparent.hoverThumbColor": "99",
            "Transparent.hoverThumbBorderColor": "00", "Transparent.hoverTrackColor": "1a"}.items()},
        "Slider": {"buttonColor": "peony", "buttonBorderColor": "set", "tickColor": "hush", "trackColor": "seam"},
        "ToolWindow.Button.DragAndDrop.buttonDropBackground": p["peony"] + "66",
        "ToolWindow.DragAndDrop.areaBackground": p["peony"] + "4d",
        "TrialWidget": {"Default": label("aside"), "Active": label("clover"), "Alert": label("daisy"),
                        "Expiring": label("poppy"), "Progress": label("hush")},
        "VersionControl": {
            "Log.Commit": {"currentBranchBackground": tint("bluebell", .1), "unmatchedForeground": "hush",
                           "Reference.foreground": "hush"},
            "FileHistory.Commit.selectedBranchBackground": tint("bluebell", .1),
            "MarkerPopup.borderColor": "seam", "Merge.Status.NoConflicts.foreground": "clover",
            "GitLog": {"headIconColor": "daisy", "localBranchIconColor": "clover", "remoteBranchIconColor": "peony",
                       "tagIconColor": "hush", "otherIconColor": "hush"}},
        "WelcomeScreen.Projects.actions.background": "drape",
        "Lesson.shortcutBackground": "seam",
        "UnattendedHostStatus": {"warningBackground": "daisy", "warningForeground": on_accent, "dangerBackground": "poppy"},
        "MainWindow.Tab.background": "stage",
        "PresentationAssistant.Pale": {"Popup.border": "seam", "PopupBackground": "drape", "keymapLabel": "hush"},
        "HelpBrowser.titleHighlightForeground": "peony",
        "DataSummary.Chart.barColor": "bluebell",
        # Text the parent theme fixes to black, white or its own greys
        **{k: "verse" for k in (
            "Label.foreground", "Label.selectedForeground", "Table.foreground", "Table.lightSelectionForeground",
            "Tree.foreground", "Link.foreground", "SpeedSearch.foreground", "Editor.foreground",
            "DefaultTabs.underlinedTabForeground", "EditorTabs.underlinedTabForeground",
            "ToolWindow.HeaderTab.underlinedTabForeground", "ToolWindow.HeaderTab.underlinedTabInactiveForeground",
            "BookmarkMnemonicAssigned.foreground", "BookmarkMnemonicAvailable.foreground", "Notification.errorForeground",
            "OptionPane.messageForeground", "TitledBorder.titleColor", "FlameGraph.Tooltip.foreground",
            "ToolTip.Learning.foreground", "VersionControl.RefLabel.foreground", "PresentationAssistant.Pale.Popup.foreground",
            "ParameterInfo.foreground", "ParameterInfo.currentParameterForeground", "DragAndDrop.areaForeground",
            "SearchEverywhere.Tab.selectedForeground", "text", "textText", "infoText", "controlText")},
        **{k: "hush" for k in (
            "Plugins.SectionHeader.foreground", "Lesson.stepNumberForeground", "TitlePane.inactiveInfoForeground",
            "ParameterInfo.infoForeground", "Component.iconColor", "ComboBox.ArrowButton.iconColor",
            "VersionControl.HgLog.tagIconColor", "VersionControl.GitCommits.graphColor", "textInactiveText")},
        "ParameterInfo": {"background": "drape", "borderColor": "seam", "lineSeparatorColor": "seam",
                          "disabledForeground": "hush", "currentOverloadBackground": "seam"},
        "BookmarkMnemonicCurrent": {"background": "peony", "foreground": on_accent},
        "Bookmark": {"iconBackground": "daisy", "Mnemonic.iconBackground": tint("daisy", .2),
                     "Mnemonic.iconBorderColor": "daisy", "Mnemonic.iconForeground": "verse"},
        "Counter": {"background": "seam", "foreground": "lead"},
        "ProgressBar": {"progressCounterBackground": "bluebell", "progressCounterForeground": on_accent},
        "Lesson.Badge": {"newLessonBackground": "clover", "newLessonForeground": on_accent},
        "Notification": {"errorBackground": tint("poppy", .15), "errorBorderColor": tint("poppy", .5)},
        "Debugger.Variables.errorMessageForeground": "poppy", "Debugger.Variables.exceptionForeground": "poppy",
        "Component.hoverIconColor": "verse", "Hyperlink.linkColor": "bluebell", "Focus.color": "peony",
        "PopupMenu.translucentBackground": "drape", "control": "set", "window": "set",
        "Tag.background": "seam", "Tree.selectionBorderColor": "seam", "Popup.inactiveBorderColor": "seam",
        "DragAndDrop.areaBorderColor": "peony", "WelcomeScreen.Projects.actions.selectionBorderColor": "peony",
        "StatusBar.LightEditBackground": "drape", "MainWindow.FullScreeControl.Background": "seam",
        "ToolWindow.HeaderTab.selectedBackground": "drape", "ToolWindow.HeaderTab.selectedInactiveBackground": "drape",
        "Table.hoverInactiveBackground": "drape", "Table.lightSelectionInactiveBackground": "drape",
        "VersionControl.Log.Commit.hoveredBackground": "drape",
        "Review.Timeline.Thread.Diff.AnchorLine": tint("daisy", .2),
        "CombinedDiff.BlockBorder.selectedActiveColor": "peony", "CombinedDiff.BlockBorder.selectedInactiveColor": "seam",
        "FlameGraph.Tooltip.scaleBackground": "seam", "FlameGraph.Tooltip.scaleColor": "bluebell",
        "Badge.blueSecondaryBackground": tint("bluebell", .15), "Badge.greenSecondaryBackground": tint("clover", .15),
        "Badge.purpleSecondaryBackground": tint("peony", .15),
        "NuGet.section": {"background": "drape", "hoverBackground": "seam"},
        "PackageSearch.PackageTagSelected": {"background": "seam", "foreground": "lead"},
        "Tooltip.Learning": {"spanBackground": "seam", "spanForeground": "verse", "stepNumberForeground": "hush"},
        "ManagedIdeBadgeBorder": "seam", "ManagedIdeBadgeBackground": "drape",
        "ManagedIdeBadgeBackgroundHover": "seam", "ManagedIdeMenuItemHover": "seam",
    }
    return {"name": name, "author": "Vinicius Pessonio de Oliveira", "dark": dark,
            "parentTheme": "Islands Dark" if dark else "Islands Light",
            "editorScheme": f"/themes/ophelia-{variant}.xml", "colors": colors, "ui": ui}


# What each kind of code is coloured, by the IDE's names for them.
# "ReSharper" names are Rider's.
SYNTAX = {
    "peony": """DEFAULT_KEYWORD JAVA_KEYWORD GROOVY_KEYWORD VELOCITY_KEYWORD XPATH.KEYWORD DEFAULT_TAG CUSTOM_KEYWORD1_ATTRIBUTES JSP_DIRECTIVE_NAME KOTLIN_LABEL
        HTML_TAG HTML_TAG_NAME XML_TAG XML_TAG_NAME XML_NS_PREFIX XML_PROLOGUE JS.KEYWORD TS.KEYWORD JSON.KEYWORD
        CSS.TAG_NAME CSS.KEYWORD CSS.IMPORTANT LESS_TAG_NAME LESS_KEYWORD LESS_IMPORTANT SASS_TAG_NAME SASS_KEYWORD
        SASS_IMPORTANT SASS_DEFAULT SASS_GLOBAL SASS_OPTIONAL SASS_EXTEND SASS_RULE SASS_DIRECTIVE SQL_KEYWORD DOCKER_KEYWORD
        DOCKER_KEYWORD_OPERATIONS YAML_ANCHOR REGEXP.META BASH.KEYWORD MARKDOWN_HEADER_MARKER MARKDOWN_LIST_MARKER
        MARKDOWN_BLOCK_QUOTE_MARKER MARKDOWN_HRULE HAML_TAG JADE_STATEMENTS MERMAID_KEYWORD XPATH.XPATH_NAME
        osmorc.headerName VELOCITY_DIRECTIVE GD_KEYWORD GD_FLOW_KEYWORDS ReSharper.PREPROCESSOR_KEYWORD
        ReSharper.CONTROL_FLOW_KEYWORD ReSharper.CONTROL_TRANSFER_KEYWORD ReSharper.CSHARP_ACCESSOR_IDENTIFIER
        ReSharper.IL_KEYWORD ReSharper.IL_INSTRUCTION ReSharper.JSDOC_KEYWORD ReSharper.ASP_NET_RAZOR_KEYWORD
        ReSharper.ASP_NET_BLOCK_TAG ReSharper.ASP_NET_RAZOR_CODE_BLOCK_TAG INLINE_PROMPT
        BLOCK_TERMINAL_GENERATE_COMMAND_PROMPT_TEXT INLINE_PROMPT_PROGRESS_DARK INLINE_PROMPT_PROGRESS_LIGHT""",
    "bluebell": """DEFAULT_FUNCTION_DECLARATION DEFAULT_FUNCTION_CALL DEFAULT_INSTANCE_METHOD DEFAULT_STATIC_METHOD
        STATIC_METHOD_ATTRIBUTES CUSTOM_KEYWORD3_ATTRIBUTES JS.GLOBAL_FUNCTION JS.INSTANCE_MEMBER_FUNCTION
        JS.STATIC_MEMBER_FUNCTION TS.GLOBAL_FUNCTION TS.INSTANCE_MEMBER_FUNCTION TS.STATIC_MEMBER_FUNCTION
        CSS.FUNCTION LESS_FUNCTION SASS_FUNCTION SASS_MIXIN SQL_PROCEDURE XPATH.FUNCTION BASH.EXTERNAL_COMMAND
        BASH.INTERNAL_COMMAND BASH.FUNCTION_CALL BASH.FUNCTION_DEF_NAME GO_BUILTIN_FUNCTION_CALL GO_EXPORTED_FUNCTION
        GO_LOCAL_FUNCTION GO_EXPORTED_FUNCTION_CALL GO_LOCAL_FUNCTION_CALL KOTLIN_PACKAGE_FUNCTION_CALL
        KOTLIN_DYNAMIC_FUNCTION_CALL IntelliJComposableCallTextAttributes com.jetbrains.cmake.COMMAND
        GD_METHOD_CALL GD_STATIC_METHOD_CALL GD_METHOD_DECLARATION GD_GLOBAL_FUNCTION NG.SIGNAL
        ReSharper.EXTENSION_METHOD_IDENTIFIER ReSharper.CSHARP_EXTENSION_METHOD_IDENTIFIER ReSharper.JS_FUNCTION_IDENTIFIER
        ReSharper.CPP_OVERLOADED_OPERATOR_IDENTIFIER ReSharper.ST_METHOD ReSharper.CPP_GLOBAL_FUNCTION_IDENTIFIER MERMAID_EDGE JADE_FILE_PATH
        DOC_COMMENT_LINK ATTR_INTERNAL_CALL_ID CODE_VISION_HOVERED HTTP_REQUEST_PARAMETER_NAME""",
    "clover": """DEFAULT_STRING CUSTOM_STRING_ATTRIBUTES HTML_ATTRIBUTE_VALUE XML_ATTRIBUTE_VALUE CSS.STRING JS.STRING
        TS.STRING JSON.STRING LESS_STRING SASS_STRING SQL_STRING DOCKER_STRING REGEXP.CHARACTER YAML_SCALAR_STRING
        YAML_SCALAR_DSTRING YAML_SCALAR_VALUE YAML_SCALAR_LIST PROPERTIES.VALUE MARKDOWN_CODE_SPAN MARKDOWN_CODE_BLOCK
        BASH.STRING BASH.RAW_STRING BASH.HERE_DOC GD_STRING GD_STRING_NAME GD_NODE_PATH GD_NODE_STRING_PATH TSCN_STRING TSCN_RES_STRING
        MERMAID_TITLE GHERKIN_PYSTRING ReSharper.ASP_NET_ATTRIBUTE_VALUE ReSharper.IL_STRING_LITERAL""",
    "frost": """DEFAULT_CLASS_NAME DEFAULT_INTERFACE_NAME DEFAULT_CLASS_REFERENCE DEFAULT_METADATA DEFAULT_ATTRIBUTE
        DEFAULT_PREDEFINED_SYMBOL TYPE_PARAMETER_NAME_ATTRIBUTES ANNOTATION_ATTRIBUTE_NAME_ATTRIBUTES CUSTOM_KEYWORD2_ATTRIBUTES
        HTML_ATTRIBUTE_NAME XML_ATTRIBUTE_NAME HTML_CUSTOM_TAG_NAME XML_CUSTOM_TAG_NAME JS.JSX_CLIENT_COMPONENT
        JS.CLASS JS.MODULE_NAME TS.CLASS TS.INTERFACE TS.MODULE_NAME TS.TYPE_PARAMETER JSON.PROPERTY_KEY YAML_SCALAR_KEY
        PROPERTIES.KEY org.toml.KEY CSS.PROPERTY_NAME CSS.IDENT CSS.PSEUDO LESS_PROPERTY_NAME LESS_IDENT LESS_ID_SELECTOR
        LESS_PSEUDO SASS_PROPERTY_NAME SASS_IDENTIFIER SASS_ID_SELECTOR SASS_PSEUDO SASS_ATTRIBUTE HAML_CLASS HAML_ID
        SQL_TABLE SQL_SCHEMA SQL_TYPE SQL_DATABASE_OBJECT SQL_SYNTHETIC_ENTITY GO_BUILTIN_TYPE_REFERENCE GO_TYPE_REFERENCE
        KOTLIN_NAMED_ARGUMENT MARKDOWN_CODE_FENCE_LANGUAGE REGEXP.NAME REGEXP.CHAR_CLASS GD_ENGINE_TYPE GD_CLASS_TYPE
        GD_BASE_TYPE GD_ANNOTATION TSCN_NODE_TYPE TSCN_NODE_RESOURCE TSCN_ATTRIBUTES MERMAID_GENERIC MERMAID_DIAGRAM_NAME
        osmorc.attributeName osmorc.directiveName
        ReSharper.CPP_CLASS_IDENTIFIER ReSharper.CPP_STRUCT_IDENTIFIER ReSharper.CPP_ENUM_IDENTIFIER ReSharper.CPP_UNION_IDENTIFIER
        ReSharper.CPP_TYPEDEF_IDENTIFIER ReSharper.CPP_TEMPLATE_PARAMETER_IDENTIFIER KOTLIN_TYPE_PARAMETER ANNOTATION_NAME_ATTRIBUTES
        ReSharper.CLASS_IDENTIFIER ReSharper.STATIC_CLASS_IDENTIFIER ReSharper.STRUCT_IDENTIFIER ReSharper.ENUM_IDENTIFIER
        ReSharper.INTERFACE_IDENTIFIER ReSharper.DELEGATE_IDENTIFIER ReSharper.TYPE_PARAMETER_IDENTIFIER
        ReSharper.CPP_LOCAL_TYPEDEF_IDENTIFIER ReSharper.CPP_PREPROCESSOR_MACRO_IDENTIFIER ReSharper.CPP_DEPENDENT_NAME_IDENTIFIER
        ReSharper.CPP_UE4_REFLECTION_SPECIFIER_IDENTIFIER ReSharper.JSDOC_TYPE_ANNOTATION ReSharper.JSDOC_TYPE_ANNOTATION_KEYWORD
        ReSharper.JSDOC_TYPE_DEFINITION ReSharper.ST_TYPE ReSharper.ASP_NET_ATTRIBUTE_NAME ReSharper.ASP_NET_DIRECTIVE_NAME
        ReSharper.ASP_NET_RAZOR_TAG_HELPER_ATTRIBUTE ReSharper.ASP_NET_RAZOR_TAG_HELPER_ELEMENT
        ReSharper.ASP_NET_RUN_AT_ATTRIBUTE ReSharper.HTML_ID_ATTRIBUTE ReSharper.JS_PROPERTY_IDENTIFIER""",
    "blush": """DEFAULT_NUMBER DEFAULT_CONSTANT DEFAULT_ENTITY DEFAULT_VALID_STRING_ESCAPE CUSTOM_NUMBER_ATTRIBUTES
        CUSTOM_KEYWORD4_ATTRIBUTES CUSTOM_VALID_STRING_ESCAPE_ATTRIBUTES STATIC_FINAL_FIELD_ATTRIBUTES HTML_ENTITY_REFERENCE
        XML_ENTITY_REFERENCE CSS.NUMBER CSS.COLOR CSS.UNICODE.RANGE JS.NUMBER JS.VALID_STRING_ESCAPE TS.NUMBER
        TS.VALID_STRING_ESCAPE JSON.NUMBER JSON.VALID_ESCAPE LESS_NUMBER LESS_COLOR LESS_UNICODE_RANGE SASS_NUMBER SASS_COLOR
        SASS_UNICODE_RANGE SASS_CONSTANT SASS_INTERPOLATION SQL_NUMBER DOCKER_NUMBER PROPERTIES.VALID_STRING_ESCAPE org.toml.NUMBER
        org.toml.BOOLEAN org.toml.DATE REGEXP.ESC_CHARACTER REGEXP.QUOTE_CHARACTER REGEXP.QUANTIFIER GHERKIN_REGEXP_PARAMETER
        GO_BUILTIN_CONSTANT GO_LOCAL_CONSTANT GO_PACKAGE_EXPORTED_CONSTANT GO_PACKAGE_LOCAL_CONSTANT GD_NUMBER GD_STRING_FORMAT
        MERMAID_CONSTANT KOTLIN_COROUTINE_DEBUGGER_VALUE ReSharper.CPP_ENUM_ENUMERATOR_IDENTIFIER
        ReSharper.FORMAT_STRING_ITEM ReSharper.FORMAT_STRING_ITEM_2 ReSharper.STRING_ESCAPE_CHARACTER_2
        ReSharper.IL_CONSTANT_LITERAL ReSharper.JS_BLOCK_LOCAL_CONSTANT_IDENTIFIER
        ReSharper.ASP_NET_ROUTE_TEMPLATE_PARAMETER ReSharper.ASP_NET_ROUTE_TEMPLATE_TOKEN_SUBSTITUTION""",
    "verse": """DEFAULT_IDENTIFIER DEFAULT_LOCAL_VARIABLE DEFAULT_PARAMETER DEFAULT_GLOBAL_VARIABLE DEFAULT_INSTANCE_FIELD
        DEFAULT_STATIC_FIELD DEFAULT_LABEL INSTANCE_FIELD_ATTRIBUTES STATIC_FIELD_ATTRIBUTES TEMPLATE_VARIABLE_ATTRIBUTES
        CONSOLE_NORMAL_OUTPUT CONSOLE_PARAMETER LOG_INFO_OUTPUT XML_TAG_DATA HTML_CODE HAML_TEXT JS.GLOBAL_VARIABLE JS.LOCAL_VARIABLE
        JS.PARAMETER JS.INSTANCE_MEMBER_VARIABLE JS.STATIC_MEMBER_VARIABLE JS.LABEL TS.GLOBAL_VARIABLE TS.LOCAL_VARIABLE
        TS.PARAMETER TS.INSTANCE_MEMBER_VARIABLE TS.STATIC_MEMBER_VARIABLE CSS.PROPERTY_VALUE LESS_VARIABLE LESS_PROPERTY_VALUE
        SASS_VARIABLE SASS_PROPERTY_VALUE SQL_COLUMN SQL_LOCAL_ALIAS SQL_PARAMETER SQL_VARIABLE SQL_LABEL DOCKER_VARIABLE YAML_TEXT
        BASH.VAR_USE BASH.VAR_DEF BASH.VAR_USE_COMPOSED GO_BUILTIN_VARIABLE GO_METHOD_RECEIVER GO_PACKAGE GO_SHADOWING_VARIABLE
        VELOCITY_REFERENCE XPATH.XPATH_VARIABLE COFFEESCRIPT.GLOBAL_VARIABLE KOTLIN_CLOSURE_DEFAULT_PARAMETER MERMAID_IDENTIFIER
        JADE_JS_BLOCK GD_MEMBER GD_GLOBAL_VARIABLE_AUTOLOAD GD_GLOBAL_VARIABLE_BUILT_IN TSCN_MEMBER_REF HTTP_REQUEST_PARAMETER_VALUE
        BLOCK_TERMINAL_COMMAND DEBUG_THREAD_LABEL ReSharper.NAMESPACE_IDENTIFIER ReSharper.EVENT_IDENTIFIER
        ReSharper.MUTABLE_LOCAL_VARIABLE_IDENTIFIER ReSharper.CPP_GLOBAL_VARIABLE_IDENTIFIER
        ReSharper.CPP_LOCAL_VARIABLE_IDENTIFIER ReSharper.CPP_STRUCT_FIELD_IDENTIFIER ReSharper.CPP_CLASS_FIELD_IDENTIFIER ReSharper.CPP_UNION_MEMBER_IDENTIFIER
        ReSharper.JS_BLOCK_LOCAL_VARIABLE_IDENTIFIER ReSharper.JS_LOCAL_VARIABLE_IDENTIFIER ReSharper.JS_PARAMETER_IDENTIFIER
        ReSharper.JS_UNKNOWN_PROPERTY_IDENTIFIER ReSharper.JSDOC_PARAMETER_OR_PROPERTY_IDENTIFIER""",
    "aside": """DEFAULT_OPERATION_SIGN DEFAULT_BRACES DEFAULT_BRACKETS DEFAULT_PARENTHS DEFAULT_COMMA DEFAULT_SEMICOLON DEFAULT_DOT
        CONSOLE_SYSTEM_OUTPUT CSS.BRACES CSS.BRACKETS CSS.COLON CSS.COMMA CSS.DOT CSS.OPERATORS CSS.PARENTHESES CSS.SEMICOLON
        JS.BRACES JS.BRACKETS JS.COMMA JS.DOT JS.OPERATION_SIGN JS.PARENTHS JS.SEMICOLON JS.FUNCTION_ARROW TS.BRACES TS.BRACKETS
        TS.COMMA TS.DOT TS.OPERATION_SIGN TS.PARENTHS TS.SEMICOLON TS.FUNCTION_ARROW JSON.BRACES JSON.BRACKETS JSON.COLON JSON.COMMA
        LESS_BRACES LESS_BRACKETS LESS_COLON LESS_COMMA LESS_DOT LESS_OPERATORS LESS_PARENTHESES LESS_SEMICOLON LESS_JS_CODE_DELIM
        SASS_BRACES SASS_BRACKETS SASS_COLON SASS_COMMA SASS_DOT SASS_OPERATORS SASS_PARENTHESES SASS_SEMICOLON SQL_BRACES
        SQL_BRACKETS SQL_COMMA SQL_DOT SQL_PARENS SQL_SEMICOLON DOCKER_BRACKETS DOCKER_COMMA DOCKER_DOT DOCKER_PARENTH YAML_SIGN
        PROPERTIES.KEY_VALUE_SEPARATOR REGEXP.BRACES REGEXP.BRACKETS REGEXP.PARENTHS REGEXP.COMMA REGEXP.DOT REGEXP.OPTIONS
        KOTLIN_FUNCTION_LITERAL_BRACES_AND_ARROW MARKDOWN_TABLE_SEPARATOR MARKDOWN_BOLD_MARKER MARKDOWN_ITALIC_MARKER
        MARKDOWN_CODE_SPAN_MARKER MARKDOWN_CODE_FENCE_MARKER MARKDOWN_FRONT_MATTER_HEADER_DELIMITER MERMAID_FRONTMATTER_DELIMITER
        BASH.HERE_DOC_START BASH.HERE_DOC_END""",
    "hush": """DEFAULT_LINE_COMMENT DEFAULT_BLOCK_COMMENT DEFAULT_DOC_COMMENT DEFAULT_DOC_MARKUP CUSTOM_LINE_COMMENT_ATTRIBUTES
        CUSTOM_MULTI_LINE_COMMENT_ATTRIBUTES XML_COMMENT HTML_COMMENT CSS.COMMENT LESS_COMMENT SASS_COMMENT JS.LINE_COMMENT
        JS.BLOCK_COMMENT JS.DOC_COMMENT JS.DOC_MARKUP TS.LINE_COMMENT TS.BLOCK_COMMENT TS.DOC_COMMENT TS.DOC_MARKUP
        JSON.LINE_COMMENT JSON.BLOCK_COMMENT SQL_COMMENT YAML_COMMENT DOCKER_COMMENTS REGEXP.COMMENT PROPERTIES.LINE_COMMENT
        MARKDOWN_COMMENT BASH.LINE_COMMENT BASH.SHEBANG HAML_COMMENT GO_COMMENT_REFERENCE GD_COMMENT GD_DOC_COMMENT
        ReSharper.JS_XML_DOCUMENTATION_COMMENT ReSharper.IL_COMMENT ReSharper.IL_CODE_LABEL ReSharper.LATE_BOUND_IDENTIFIER
        ReSharper.INACTIVE_PREPROCESSOR_BRANCH NOT_USED_ELEMENT_ATTRIBUTES DEBUGGER_INLINED_VALUES
        DEBUGGER_INLINED_VALUES_EXECUTION_LINE LOG_DEBUG_OUTPUT LOG_EXPIRED_ENTRY LOG_VERBOSE_OUTPUT CODE_VISION_DEFAULT
        INLINE_SUGGESTION INLAY_TEXT_WITHOUT_BACKGROUND INLAY_BUTTON_HINT GRID_NULL_VALUE HTTP_REQUEST_MULTIPART_BOUNDARY
        JUPYTER_INLINE_VALUES STRUCTURE_VIEW_CODE_CELL_ATTRIBUTES""",
    "daisy": "LOG_WARNING_OUTPUT GD_WARNING DEBUGGER_INLINED_VALUES_MODIFIED",
    "poppy": """CONSOLE_ERROR_OUTPUT LOG_ERROR_OUTPUT GD_DANGER JADE_FILTER_NAME $INVALID_PREFIX $READ_ONLY_PREFIX
        $HAS_READ_ONLY_CHILD""",
}
WAVE, STRIKE, UNDERLINE = "2", "3", "1"


def scheme(variant):
    p = PALETTE[variant]
    name, dark = VARIANTS[variant]
    tint = lambda c, t: mix(p["set"], p[c], t)
    attrs = {}

    def put(keys, fg=None, bg=None, font=None, effect=None, kind=UNDERLINE, stripe=None):
        c = lambda v: v and p.get(v, v)
        for k in keys.split():
            assert k not in attrs, f"{k} is set twice"
            attrs[k.replace("~", " ")] = {n: v for n, v in {
                "FOREGROUND": c(fg), "BACKGROUND": c(bg), "FONT_TYPE": font, "EFFECT_COLOR": c(effect),
                "EFFECT_TYPE": kind if effect else None, "ERROR_STRIPE_COLOR": c(stripe)}.items() if v}

    for colour, keys in SYNTAX.items():
        put(keys, colour)
    put("TEXT", "verse", "set")
    put("DEFAULT_DOC_COMMENT_TAG DEFAULT_DOC_COMMENT_TAG_VALUE JS.DOC_TAG TS.DOC_TAG GD_NOTE", "aside")
    put("Static~method~access List/map~to~object~conversion", "bluebell")
    put("Static~property~reference~ID Instance~property~reference~ID Closure~braces", "verse")
    put("Unresolved~reference~access", "hush", effect="hush")
    put("Scala~Type~Alias Scala~Type~parameter", "frost")
    put("DEFAULT_REASSIGNED_LOCAL_VARIABLE DEFAULT_REASSIGNED_PARAMETER KOTLIN_MUTABLE_VARIABLE "
        "IMPLICIT_ANONYMOUS_CLASS_PARAMETER_ATTRIBUTES SQL_OUTER_QUERY_COLUMN", "verse", effect="hush")
    put("JS.REGEXP TS.REGEXP", "blush")

    # Links
    put("HYPERLINK_ATTRIBUTES CTRL_CLICKABLE CSS.URL LESS_URL SASS_URL MARKDOWN_AUTO_LINK MARKDOWN_LINK_DESTINATION "
        "FOLLOWED_HYPERLINK_ATTRIBUTES ReSharper.ST_HYPERLINK ReSharper.ST_PATH ReSharper.PATH_IDENTIFIER",
        "bluebell", effect="bluebell")
    put("MARKDOWN_LINK_TEXT MARKDOWN_LINK_LABEL MARKDOWN_IMAGE", "bluebell")
    put("DEFAULT_HIGHLIGHTED_REFERENCE INACTIVE_HYPERLINK_ATTRIBUTES", effect="hush")
    put("REFERENCE_HYPERLINK_COLOR", "bluebell", effect="bluebell")

    # Markdown
    put(" ".join(f"MARKDOWN_HEADER_LEVEL_{n}" for n in range(1, 7)), "lead", font="1")
    put("MARKDOWN_HEADER", "lead", font="1")
    put("MARKDOWN_BOLD", "lead", font="1")
    put("MARKDOWN_ITALIC", "verse", font="2")
    put("MARKDOWN_STRIKE_THROUGH", "hush", effect="hush", kind=STRIKE)
    put("MARKDOWN_BLOCK_QUOTE", "aside", font="2")
    put("MARKDOWN_CODE_FENCE", "verse")

    # Problems
    put("ERRORS_ATTRIBUTES GRID_ERROR_VALUE", effect="poppy", kind=WAVE, stripe="poppy")
    put("WRONG_REFERENCES_ATTRIBUTES KOTLIN_RESOLVED_TO_ERROR", "poppy", stripe="poppy")
    put("WARNING_ATTRIBUTES GENERIC_SERVER_ERROR_OR_WARNING", effect="daisy", kind=WAVE, stripe="daisy")
    put("INFO_ATTRIBUTES", effect="hush", kind=WAVE, stripe="hush")
    put("SUGGESTION ReSharper.HINT", effect="clover", kind=WAVE)
    put("TYPO", effect="hush", kind=WAVE)
    put("DEPRECATED_ATTRIBUTES", effect="hush", kind=STRIKE)
    put("MARKED_FOR_REMOVAL_ATTRIBUTES", effect="poppy", kind=STRIKE)
    put("RUNTIME_ERROR", effect="daisy", stripe="poppy")
    put("BAD_CHARACTER CSS.BAD_CHARACTER JS.BADCHARACTER TS.BADCHARACTER LESS_BAD_CHARACTER SASS_BAD_CHARACTER "
        "SQL_BAD_CHARACTER REGEXP.BAD_CHARACTER GD_BAD_CHARACTER DEFAULT_INVALID_STRING_ESCAPE "
        "CUSTOM_INVALID_STRING_ESCAPE_ATTRIBUTES REGEXP.INVALID_STRING_ESCAPE JS.INVALID_STRING_ESCAPE "
        "JSON.INVALID_ESCAPE TS.INVALID_STRING_ESCAPE PROPERTIES.INVALID_STRING_ESCAPE", "poppy", effect="poppy", kind=WAVE)
    put("REGEXP.REDUNDANT_ESCAPE", "hush", effect="hush")
    put("DELETED_TEXT_ATTRIBUTES", "hush", effect="poppy", kind=STRIKE)
    put("TEXT_STYLE_ERROR", effect="poppy")
    put("TEXT_STYLE_WARNING ReSharper.ST_SUSPICIOUS_TEXT", effect="daisy")
    put("TODO_DEFAULT_ATTRIBUTES", "daisy", font="1", stripe="daisy")

    # Search, braces and where the cursor is
    find = tint("daisy", .35)
    put("SEARCH_RESULT_ATTRIBUTES TEXT_SEARCH_RESULT_ATTRIBUTES", bg=find, stripe="daisy")
    put("WRITE_SEARCH_RESULT_ATTRIBUTES", bg=tint("peony", .35), stripe="peony")
    put("IDENTIFIER_UNDER_CARET_ATTRIBUTES", bg="drape", effect="seam", kind="0", stripe="hush")
    put("WRITE_IDENTIFIER_UNDER_CARET_ATTRIBUTES", bg=tint("peony", .18), stripe="peony")
    put("MATCHED_BRACE_ATTRIBUTES", "peony", bg="drape", font="1")
    put("UNMATCHED_BRACE_ATTRIBUTES", "poppy", bg=tint("poppy", .15))
    put("MATCHED_TAG_NAME MARKDOWN_DEFINITION TERMINAL_COMMAND_TO_RUN_USING_IDE", bg="drape")
    put("LIVE_TEMPLATE_ATTRIBUTES", effect="peony", kind="0")
    put("LIVE_TEMPLATE_INACTIVE_SEGMENT", effect="hush", kind="0")
    put("BOOKMARKS_ATTRIBUTES", stripe="bluebell")

    # Folds, hints and panels
    put("FOLDED_TEXT_ATTRIBUTES", "aside", "drape")
    put("INLAY_DEFAULT INLINE_PARAMETER_HINT", "hush", "drape")
    put("INLINE_PARAMETER_HINT_CURRENT INLINE_PARAMETER_HINT_HIGHLIGHTED", "verse", "seam")
    put("INLAY_BUTTON_DEFAULT", "hush", effect="seam")
    put("INLAY_BUTTON_FOCUSED INLAY_BUTTON_HOVERED", "verse", effect="hush")
    put("AI_INLAY_BUTTON_DEFAULT", "hush", effect="peony")
    put("AI_INLAY_BUTTON_FOCUSED AI_INLAY_BUTTON_HOVERED", "verse", effect="peony")
    put("CODE_LENS_BORDER_COLOR", effect="seam")
    put("BREADCRUMBS_DEFAULT", "hush")
    put("BREADCRUMBS_HOVERED BREADCRUMBS_CURRENT", "verse", "seam")
    put("BREADCRUMBS_INACTIVE", "hush")
    put("DOC_CODE_BLOCK DOC_CODE_INLINE", "verse", "drape")
    put("DOC_TIPS_SHORTCUT", "verse", effect="seam")
    put("DEFAULT_TEMPLATE_LANGUAGE_COLOR VELOCITY_SCRIPTING_BACKGROUND QUTE_BACKGROUND HAML_RUBY_CODE "
        "ReSharper.ASP_NET_RAZOR_CODE_BLOCK LESS_INJECTED_CODE", bg=mix(p["set"], p["drape"], .5))
    put("INJECTED_LANGUAGE_FRAGMENT", bg=tint("clover", .07))
    put("KOTLIN_SMART_CAST_RECEIVER KOTLIN_SMART_CAST_VALUE KOTLIN_SMART_CONSTANT TS.TYPE_GUARD", bg=tint("clover", .15))
    put("KOTLIN_PROPERTY_WITH_BACKING_FIELD", bg=tint("peony", .12))
    put("CONSOLE_USER_INPUT", "clover")
    put("CONSOLE_RANGE_TO_EXECUTE", effect="clover", kind="0")
    put("KUBERNETES_POD_STATUS_ERROR COMPOSE_SERVICE_STATUS_ERROR", "poppy", tint("poppy", .15))
    put("KUBERNETES_POD_STATUS_SUCCESS COMPOSE_SERVICE_STATUS_SUCCESS", "clover", tint("clover", .15))
    put("KUBERNETES_POD_STATUS_OTHER COMPOSE_SERVICE_STATUS_NEUTRAL", "aside", "drape")
    put("JUPYTER_SELECTED_CELL", "verse", "drape")

    # Debugger, coverage and diffs
    put("BREAKPOINT_ATTRIBUTES", bg=tint("poppy", .2))
    put("EXECUTIONPOINT_ATTRIBUTES", bg=tint("daisy", .25))
    put("NOT_TOP_FRAME_ATTRIBUTES", bg=tint("frost", .15))
    put("EVALUATED_EXPRESSION_ATTRIBUTES EVALUATED_EXPRESSION_EXECUTION_LINE_ATTRIBUTES", bg="seam")
    put("DEBUGGER_SMART_STEP_INTO_TARGET", bg=tint("peony", .2))
    put("DEBUGGER_SMART_STEP_INTO_SELECTION", bg=tint("peony", .4))
    put("LINE_FULL_COVERAGE", bg=tint("clover", .3))
    put("LINE_PARTIAL_COVERAGE", bg=tint("daisy", .3))
    put("LINE_NONE_COVERAGE", bg=tint("poppy", .3))
    put("DIFF_INSERTED", bg=tint("clover", .2), stripe=tint("clover", .6))
    put("DIFF_MODIFIED", bg=tint("bluebell", .2), stripe=tint("bluebell", .6))
    put("DIFF_DELETED", bg=tint("poppy", .2), stripe=tint("poppy", .6))
    put("DIFF_CONFLICT", bg=tint("daisy", .2), stripe=tint("daisy", .6))

    # Consoles and terminals, the same sixteen as the other ports
    names = "BLACK RED GREEN YELLOW BLUE MAGENTA CYAN WHITE".split()
    normal = [p["seam"] if dark else p["lead"]] + [p[c] for c in ("poppy", "clover", "daisy", "bluebell", "peony", "frost", "aside")]
    bright = [p["hush"], p["blush"]] + normal[2:7] + [p["lead"] if dark else p["verse"]]
    for n, a, b in zip(names, normal, bright):
        put(f"BLOCK_TERMINAL_{n}", a, a)
        put(f"BLOCK_TERMINAL_{n}_BRIGHT", b, b)
        if n == "BLACK":
            put("CONSOLE_BLACK_OUTPUT", a)
            put("CONSOLE_DARKGRAY_OUTPUT", b)
        elif n == "WHITE":
            put("CONSOLE_GRAY_OUTPUT", a)
            put("CONSOLE_WHITE_OUTPUT", b)
        else:
            put(f"CONSOLE_{n}_OUTPUT", a)
            put(f"CONSOLE_{n}_BRIGHT_OUTPUT", b)
    put("BLOCK_TERMINAL_SEARCH_ENTRY", "lead", find)
    put("BLOCK_TERMINAL_CURRENT_SEARCH_ENTRY", "stage", "peony")
    for n, c in enumerate(("bluebell", "clover", "daisy", "peony", "frost")):
        put(f"RAINBOW_COLOR{n}", c)

    colors = {
        "CARET_COLOR": "peony", "CARET_ROW_COLOR": "drape", "SELECTION_BACKGROUND": "seam",
        "GUTTER_BACKGROUND": "set", "EDITOR_GUTTER_BACKGROUND": "set", "CONSOLE_BACKGROUND_KEY": "set",
        "LINE_NUMBERS_COLOR": "hush", "LINE_NUMBER_ON_CARET_ROW_COLOR": "lead",
        "INDENT_GUIDE": "drape", "VISUAL_INDENT_GUIDE": "drape", "SELECTED_INDENT_GUIDE": "seam",
        "MATCHED_BRACES_INDENT_GUIDE_COLOR": "hush", "STRING_CONTENT_INDENT_GUIDE": "seam",
        "RIGHT_MARGIN_COLOR": "drape", "METHOD_SEPARATORS_COLOR": "seam", "TEARLINE_COLOR": "seam",
        "SELECTED_TEARLINE_COLOR": "hush", "WHITESPACES": "seam", "SOFT_WRAP_SIGN_COLOR": "hush",
        "FOLDED_TEXT_BORDER_COLOR": "seam", "DIFF_SEPARATORS_BACKGROUND": "drape",
        "ADDED_LINES_COLOR": "clover", "MODIFIED_LINES_COLOR": "bluebell", "DELETED_LINES_COLOR": "poppy",
        "WHITESPACES_MODIFIED_LINES_COLOR": "daisy", "IGNORED_ADDED_LINES_BORDER_COLOR": "clover",
        "IGNORED_MODIFIED_LINES_BORDER_COLOR": "bluebell", "IGNORED_DELETED_LINES_BORDER_COLOR": "poppy",
        "DOCUMENTATION_COLOR": "drape", "LOOKUP_COLOR": "drape", "INFORMATION_HINT": "drape", "HINT_BORDER": "seam",
        "ERROR_HINT": tint("poppy", .2), "QUESTION_HINT": tint("bluebell", .2), "PROMOTION_PANE": tint("bluebell", .2),
        "NOTIFICATION_BACKGROUND": tint("bluebell", .2), "RECENT_LOCATIONS_SELECTION": "drape",
        "DOC_COMMENT_GUIDE": "seam", "DOC_COMMENT_LINK": "bluebell",
        "INLINE_REFACTORING_SETTINGS_DEFAULT": "drape", "INLINE_REFACTORING_SETTINGS_FOCUSED": "seam",
        "INLINE_REFACTORING_SETTINGS_HOVERED": "seam",
        "READONLY_BACKGROUND": "set", "READONLY_FRAGMENT_BACKGROUND": "drape",
        "ANNOTATIONS_COLOR": "hush", "ANNOTATIONS_LAST_COMMIT_COLOR": "verse",
        "BLOCK_TERMINAL_SELECTED_BLOCK_BACKGROUND": "drape", "BLOCK_TERMINAL_INACTIVE_SELECTED_BLOCK_BACKGROUND": "drape",
    }
    colors |= {f"VCS_ANNOTATIONS_COLOR_{n}": tint("bluebell", .36 - n * .06) for n in range(1, 6)}
    status = {"clover": "ADDED addedOutside COPIED", "daisy": "MODIFIED modifiedOutside RENAMED SWITCHED",
              "poppy": "DELETED IDEA_FILESTATUS_DELETED_FROM_FILE_SYSTEM changelistConflict "
                       "IDEA_FILESTATUS_MERGED_WITH_CONFLICTS IDEA_FILESTATUS_MERGED_WITH_BOTH_CONFLICTS "
                       "IDEA_FILESTATUS_MERGED_WITH_PROPERTY_CONFLICTS",
              "bluebell": "UNKNOWN NOT_CHANGED_IMMEDIATE NOT_CHANGED_RECURSIVE HIJACKED",
              "peony": "MERGED", "hush": "IDEA_FILESTATUS_IGNORED OBSOLETE"}
    for c, keys in status.items():
        colors |= {f"FILESTATUS_{k}": c for k in keys.split()}
    for prefix in ("ScrollBar.", "ScrollBar.Transparent.", "ScrollBar.Mac.", "ScrollBar.Mac.Transparent."):
        colors |= {prefix + "thumbColor": p["hush"] + "59", prefix + "hoverThumbColor": p["hush"] + "99",
                   prefix + "thumbBorderColor": p["hush"] + "00", prefix + "hoverThumbBorderColor": p["hush"] + "00"}

    hexa = lambda v: p.get(v, v).lstrip("#")
    out = [f'<scheme name="{name}" version="142" parent_scheme="{"Darcula" if dark else "Default"}">', "  <colors>"]
    out += [f'    <option name={quoteattr(k)} value="{hexa(v)}"/>' for k, v in sorted(colors.items())]
    out += ["  </colors>", "  <attributes>"]
    for k, a in sorted(attrs.items()):
        out += [f"    <option name={quoteattr(k)}>", "      <value>"]
        out += [f'        <option name="{n}" value="{hexa(v)}"/>' for n, v in a.items()]
        out += ["      </value>", "    </option>"]
    return "\n".join(out + ["  </attributes>", "</scheme>", ""])


def main():
    files = {"META-INF/plugin.xml": HERE / "META-INF/plugin.xml",
             "META-INF/pluginIcon.svg": HERE / "META-INF/pluginIcon.svg", "LICENSE": HERE.parent / "LICENSE"}
    for v in VARIANTS:
        t, s = HERE / f"themes/ophelia-{v}.theme.json", HERE / f"themes/ophelia-{v}.xml"
        t.write_text(json.dumps(theme(v), indent=2) + "\n")
        s.write_text(scheme(v))
        files |= {f"themes/{t.name}": t, f"themes/{s.name}": s}
    version = re.search("<version>(.+?)</version>", files["META-INF/plugin.xml"].read_text())[1]
    jar = HERE / f"ophelia-jetbrains-{version}.jar"
    with zipfile.ZipFile(jar, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("META-INF/MANIFEST.MF", "Manifest-Version: 1.0\n")
        for name, path in files.items():
            z.write(path, name)
    print(jar)


if __name__ == "__main__":
    main()
