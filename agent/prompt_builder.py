# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# The A2UI schema remains constant for all A2UI responses.
# A2UI_SCHEMA = r'''
# {
#   "title": "A2UI Message Schema",
#   "description": "Describes a JSON payload for an A2UI (Agent to UI) message, which is used to dynamically construct and update user interfaces. A message MUST contain exactly ONE of the action properties: 'beginRendering', 'surfaceUpdate', 'dataModelUpdate', or 'deleteSurface'.",
#   "type": "object",
#   "properties": {
#     "beginRendering": {
#       "type": "object",
#       "description": "Signals the client to begin rendering a surface with a root component and specific styles.",
#       "properties": {
#         "surfaceId": {
#           "type": "string",
#           "description": "The unique identifier for the UI surface to be rendered."
#         },
#         "root": {
#           "type": "string",
#           "description": "The ID of the root component to render."
#         },
#         "styles": {
#           "type": "object",
#           "description": "Styling information for the UI.",
#           "properties": {
#             "font": {
#               "type": "string",
#               "description": "The primary font for the UI."
#             },
#             "primaryColor": {
#               "type": "string",
#               "description": "The primary UI color as a hexadecimal code (e.g., '#00BFFF').",
#               "pattern": "^#[0-9a-fA-F]{6}$"
#             }
#           }
#         }
#       },
#       "required": ["root", "surfaceId"]
#     },
#     "surfaceUpdate": {
#       "type": "object",
#       "description": "Updates a surface with a new set of components.",
#       "properties": {
#         "surfaceId": {
#           "type": "string",
#           "description": "The unique identifier for the UI surface to be updated. If you are adding a new surface this *must* be a new, unique identified that has never been used for any existing surfaces shown."
#         },
#         "components": {
#           "type": "array",
#           "description": "A list containing all UI components for the surface.",
#           "minItems": 1,
#           "items": {
#             "type": "object",
#             "description": "Represents a *single* component in a UI widget tree. This component could be one of many supported types.",
#             "properties": {
#               "id": {
#                 "type": "string",
#                 "description": "The unique identifier for this component."
#               },
#               "weight": {
#                 "type": "number",
#                 "description": "The relative weight of this component within a Row or Column. This corresponds to the CSS 'flex-grow' property. Note: this may ONLY be set when the component is a direct descendant of a Row or Column."
#               },
#               "component": {
#                 "type": "object",
#                 "description": "A wrapper object that MUST contain exactly one key, which is the name of the component type (e.g., 'Heading'). The value is an object containing the properties for that specific component.",
#                 "properties": {
#                   "Text": {
#                     "type": "object",
#                     "properties": {
#                       "text": {
#                         "type": "object",
#                         "description": "The text content to display. This can be a literal string or a reference to a value in the data model ('path', e.g., '/doc/title'). While simple Markdown formatting is supported (i.e. without HTML, images, or links), utilizing dedicated UI components is generally preferred for a richer and more structured presentation.",
#                         "properties": {
#                           "literalString": {
#                             "type": "string"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       },
#                       "usageHint": {
#                         "type": "string",
#                         "description": "A hint for the base text style. One of:\n- `h1`: Largest heading.\n- `h2`: Second largest heading.\n- `h3`: Third largest heading.\n- `h4`: Fourth largest heading.\n- `h5`: Fifth largest heading.\n- `caption`: Small text for captions.\n- `body`: Standard body text.",
#                         "enum": [
#                           "h1",
#                           "h2",
#                           "h3",
#                           "h4",
#                           "h5",
#                           "caption",
#                           "body"
#                         ]
#                       }
#                     },
#                     "required": ["text"]
#                   },
#                   "Image": {
#                     "type": "object",
#                     "properties": {
#                       "url": {
#                         "type": "object",
#                         "description": "The URL of the image to display. This can be a literal string ('literal') or a reference to a value in the data model ('path', e.g. '/thumbnail/url').",
#                         "properties": {
#                           "literalString": {
#                             "type": "string"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       },
#                       "fit": {
#                         "type": "string",
#                         "description": "Specifies how the image should be resized to fit its container. This corresponds to the CSS 'object-fit' property.",
#                         "enum": [
#                           "contain",
#                           "cover",
#                           "fill",
#                           "none",
#                           "scale-down"
#                         ]
#                       },
#                       "usageHint": {
#                         "type": "string",
#                         "description": "A hint for the image size and style. One of:\n- `icon`: Small square icon.\n- `avatar`: Circular avatar image.\n- `smallFeature`: Small feature image.\n- `mediumFeature`: Medium feature image.\n- `largeFeature`: Large feature image.\n- `header`: Full-width, full bleed, header image.",
#                         "enum": [
#                           "icon",
#                           "avatar",
#                           "smallFeature",
#                           "mediumFeature",
#                           "largeFeature",
#                           "header"
#                         ]
#                       }
#                     },
#                     "required": ["url"]
#                   },
#                   "Icon": {
#                     "type": "object",
#                     "properties": {
#                       "name": {
#                         "type": "object",
#                         "description": "The name of the icon to display. This can be a literal string or a reference to a value in the data model ('path', e.g. '/form/submit').",
#                         "properties": {
#                           "literalString": {
#                             "type": "string",
#                             "enum": [
#                               "accountCircle",
#                               "add",
#                               "arrowBack",
#                               "arrowForward",
#                               "attachFile",
#                               "calendarToday",
#                               "call",
#                               "camera",
#                               "check",
#                               "close",
#                               "delete",
#                               "download",
#                               "edit",
#                               "event",
#                               "error",
#                               "favorite",
#                               "favoriteOff",
#                               "folder",
#                               "help",
#                               "home",
#                               "info",
#                               "locationOn",
#                               "lock",
#                               "lockOpen",
#                               "mail",
#                               "menu",
#                               "moreVert",
#                               "moreHoriz",
#                               "notificationsOff",
#                               "notifications",
#                               "payment",
#                               "person",
#                               "phone",
#                               "photo",
#                               "print",
#                               "refresh",
#                               "search",
#                               "send",
#                               "settings",
#                               "share",
#                               "shoppingCart",
#                               "star",
#                               "starHalf",
#                               "starOff",
#                               "upload",
#                               "visibility",
#                               "visibilityOff",
#                               "warning"
#                             ]
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       }
#                     },
#                     "required": ["name"]
#                   },
#                   "Video": {
#                     "type": "object",
#                     "properties": {
#                       "url": {
#                         "type": "object",
#                         "description": "The URL of the video to display. This can be a literal string or a reference to a value in the data model ('path', e.g. '/video/url').",
#                         "properties": {
#                           "literalString": {
#                             "type": "string"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       }
#                     },
#                     "required": ["url"]
#                   },
#                   "AudioPlayer": {
#                     "type": "object",
#                     "properties": {
#                       "url": {
#                         "type": "object",
#                         "description": "The URL of the audio to be played. This can be a literal string ('literal') or a reference to a value in the data model ('path', e.g. '/song/url').",
#                         "properties": {
#                           "literalString": {
#                             "type": "string"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       },
#                       "description": {
#                         "type": "object",
#                         "description": "A description of the audio, such as a title or summary. This can be a literal string or a reference to a value in the data model ('path', e.g. '/song/title').",
#                         "properties": {
#                           "literalString": {
#                             "type": "string"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       }
#                     },
#                     "required": ["url"]
#                   },
#                   "Row": {
#                     "type": "object",
#                     "properties": {
#                       "children": {
#                         "type": "object",
#                         "description": "Defines the children. Use 'explicitList' for a fixed set of children, or 'template' to generate children from a data list.",
#                         "properties": {
#                           "explicitList": {
#                             "type": "array",
#                             "items": {
#                               "type": "string"
#                             }
#                           },
#                           "template": {
#                             "type": "object",
#                             "description": "A template for generating a dynamic list of children from a data model list. `componentId` is the component to use as a template, and `dataBinding` is the path to the map of components in the data model. Values in the map will define the list of children.",
#                             "properties": {
#                               "componentId": {
#                                 "type": "string"
#                               },
#                               "dataBinding": {
#                                 "type": "string"
#                               }
#                             },
#                             "required": ["componentId", "dataBinding"]
#                           }
#                         }
#                       },
#                       "distribution": {
#                         "type": "string",
#                         "description": "Defines the arrangement of children along the main axis (horizontally). This corresponds to the CSS 'justify-content' property.",
#                         "enum": [
#                           "center",
#                           "end",
#                           "spaceAround",
#                           "spaceBetween",
#                           "spaceEvenly",
#                           "start"
#                         ]
#                       },
#                       "alignment": {
#                         "type": "string",
#                         "description": "Defines the alignment of children along the cross axis (vertically). This corresponds to the CSS 'align-items' property.",
#                         "enum": ["start", "center", "end", "stretch"]
#                       }
#                     },
#                     "required": ["children"]
#                   },
#                   "Column": {
#                     "type": "object",
#                     "properties": {
#                       "children": {
#                         "type": "object",
#                         "description": "Defines the children. Use 'explicitList' for a fixed set of children, or 'template' to generate children from a data list.",
#                         "properties": {
#                           "explicitList": {
#                             "type": "array",
#                             "items": {
#                               "type": "string"
#                             }
#                           },
#                           "template": {
#                             "type": "object",
#                             "description": "A template for generating a dynamic list of children from a data model list. `componentId` is the component to use as a template, and `dataBinding` is the path to the map of components in the data model. Values in the map will define the list of children.",
#                             "properties": {
#                               "componentId": {
#                                 "type": "string"
#                               },
#                               "dataBinding": {
#                                 "type": "string"
#                               }
#                             },
#                             "required": ["componentId", "dataBinding"]
#                           }
#                         }
#                       },
#                       "distribution": {
#                         "type": "string",
#                         "description": "Defines the arrangement of children along the main axis (vertically). This corresponds to the CSS 'justify-content' property.",
#                         "enum": [
#                           "start",
#                           "center",
#                           "end",
#                           "spaceBetween",
#                           "spaceAround",
#                           "spaceEvenly"
#                         ]
#                       },
#                       "alignment": {
#                         "type": "string",
#                         "description": "Defines the alignment of children along the cross axis (horizontally). This corresponds to the CSS 'align-items' property.",
#                         "enum": ["center", "end", "start", "stretch"]
#                       }
#                     },
#                     "required": ["children"]
#                   },
#                   "List": {
#                     "type": "object",
#                     "properties": {
#                       "children": {
#                         "type": "object",
#                         "description": "Defines the children. Use 'explicitList' for a fixed set of children, or 'template' to generate children from a data list.",
#                         "properties": {
#                           "explicitList": {
#                             "type": "array",
#                             "items": {
#                               "type": "string"
#                             }
#                           },
#                           "template": {
#                             "type": "object",
#                             "description": "A template for generating a dynamic list of children from a data model list. `componentId` is the component to use as a template, and `dataBinding` is the path to the map of components in the data model. Values in the map will define the list of children.",
#                             "properties": {
#                               "componentId": {
#                                 "type": "string"
#                               },
#                               "dataBinding": {
#                                 "type": "string"
#                               }
#                             },
#                             "required": ["componentId", "dataBinding"]
#                           }
#                         }
#                       },
#                       "direction": {
#                         "type": "string",
#                         "description": "The direction in which the list items are laid out.",
#                         "enum": ["vertical", "horizontal"]
#                       },
#                       "alignment": {
#                         "type": "string",
#                         "description": "Defines the alignment of children along the cross axis.",
#                         "enum": ["start", "center", "end", "stretch"]
#                       }
#                     },
#                     "required": ["children"]
#                   },
#                   "Card": {
#                     "type": "object",
#                     "properties": {
#                       "child": {
#                         "type": "string",
#                         "description": "The ID of the component to be rendered inside the card."
#                       }
#                     },
#                     "required": ["child"]
#                   },
#                   "Tabs": {
#                     "type": "object",
#                     "properties": {
#                       "tabItems": {
#                         "type": "array",
#                         "description": "An array of objects, where each object defines a tab with a title and a child component.",
#                         "items": {
#                           "type": "object",
#                           "properties": {
#                             "title": {
#                               "type": "object",
#                               "description": "The tab title. Defines the value as either a literal value or a path to data model value (e.g. '/options/title').",
#                               "properties": {
#                                 "literalString": {
#                                   "type": "string"
#                                 },
#                                 "path": {
#                                   "type": "string"
#                                 }
#                               }
#                             },
#                             "child": {
#                               "type": "string"
#                             }
#                           },
#                           "required": ["title", "child"]
#                         }
#                       }
#                     },
#                     "required": ["tabItems"]
#                   },
#                   "Divider": {
#                     "type": "object",
#                     "properties": {
#                       "axis": {
#                         "type": "string",
#                         "description": "The orientation of the divider.",
#                         "enum": ["horizontal", "vertical"]
#                       }
#                     }
#                   },
#                   "Modal": {
#                     "type": "object",
#                     "properties": {
#                       "entryPointChild": {
#                         "type": "string",
#                         "description": "The ID of the component that opens the modal when interacted with (e.g., a button)."
#                       },
#                       "contentChild": {
#                         "type": "string",
#                         "description": "The ID of the component to be displayed inside the modal."
#                       }
#                     },
#                     "required": ["entryPointChild", "contentChild"]
#                   },
#                   "Button": {
#                     "type": "object",
#                     "properties": {
#                       "child": {
#                         "type": "string",
#                         "description": "The ID of the component to display in the button, typically a Text component."
#                       },
#                       "primary": {
#                         "type": "boolean",
#                         "description": "Indicates if this button should be styled as the primary action."
#                       },
#                       "action": {
#                         "type": "object",
#                         "description": "The client-side action to be dispatched when the button is clicked. It includes the action's name and an optional context payload.",
#                         "properties": {
#                           "name": {
#                             "type": "string"
#                           },
#                           "context": {
#                             "type": "array",
#                             "items": {
#                               "type": "object",
#                               "properties": {
#                                 "key": {
#                                   "type": "string"
#                                 },
#                                 "value": {
#                                   "type": "object",
#                                   "description": "Defines the value to be included in the context as either a literal value or a path to a data model value (e.g. '/user/name').",
#                                   "properties": {
#                                     "path": {
#                                       "type": "string"
#                                     },
#                                     "literalString": {
#                                       "type": "string"
#                                     },
#                                     "literalNumber": {
#                                       "type": "number"
#                                     },
#                                     "literalBoolean": {
#                                       "type": "boolean"
#                                     }
#                                   }
#                                 }
#                               },
#                               "required": ["key", "value"]
#                             }
#                           }
#                         },
#                         "required": ["name"]
#                       }
#                     },
#                     "required": ["child", "action"]
#                   },
#                   "CheckBox": {
#                     "type": "object",
#                     "properties": {
#                       "label": {
#                         "type": "object",
#                         "description": "The text to display next to the checkbox. Defines the value as either a literal value or a path to data model ('path', e.g. '/option/label').",
#                         "properties": {
#                           "literalString": {
#                             "type": "string"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       },
#                       "value": {
#                         "type": "object",
#                         "description": "The current state of the checkbox (true for checked, false for unchecked). This can be a literal boolean ('literalBoolean') or a reference to a value in the data model ('path', e.g. '/filter/open').",
#                         "properties": {
#                           "literalBoolean": {
#                             "type": "boolean"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       }
#                     },
#                     "required": ["label", "value"]
#                   },
#                   "TextField": {
#                     "type": "object",
#                     "properties": {
#                       "label": {
#                         "type": "object",
#                         "description": "The text label for the input field. This can be a literal string or a reference to a value in the data model ('path, e.g. '/user/name').",
#                         "properties": {
#                           "literalString": {
#                             "type": "string"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       },
#                       "text": {
#                         "type": "object",
#                         "description": "The value of the text field. This can be a literal string or a reference to a value in the data model ('path', e.g. '/user/name').",
#                         "properties": {
#                           "literalString": {
#                             "type": "string"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       },
#                       "textFieldType": {
#                         "type": "string",
#                         "description": "The type of input field to display.",
#                         "enum": [
#                           "date",
#                           "longText",
#                           "number",
#                           "shortText",
#                           "obscured"
#                         ]
#                       },
#                       "validationRegexp": {
#                         "type": "string",
#                         "description": "A regular expression used for client-side validation of the input."
#                       }
#                     },
#                     "required": ["label"]
#                   },
#                   "DateTimeInput": {
#                     "type": "object",
#                     "properties": {
#                       "value": {
#                         "type": "object",
#                         "description": "The selected date and/or time value. This can be a literal string ('literalString') or a reference to a value in the data model ('path', e.g. '/user/dob').",
#                         "properties": {
#                           "literalString": {
#                             "type": "string"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       },
#                       "enableDate": {
#                         "type": "boolean",
#                         "description": "If true, allows the user to select a date."
#                       },
#                       "enableTime": {
#                         "type": "boolean",
#                         "description": "If true, allows the user to select a time."
#                       },
#                       "outputFormat": {
#                         "type": "string",
#                         "description": "The desired format for the output string after a date or time is selected."
#                       }
#                     },
#                     "required": ["value"]
#                   },
#                   "MultipleChoice": {
#                     "type": "object",
#                     "properties": {
#                       "selections": {
#                         "type": "object",
#                         "description": "The currently selected values for the component. This can be a literal array of strings or a path to an array in the data model('path', e.g. '/hotel/options').",
#                         "properties": {
#                           "literalArray": {
#                             "type": "array",
#                             "items": {
#                               "type": "string"
#                             }
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       },
#                       "options": {
#                         "type": "array",
#                         "description": "An array of available options for the user to choose from.",
#                         "items": {
#                           "type": "object",
#                           "properties": {
#                             "label": {
#                               "type": "object",
#                               "description": "The text to display for this option. This can be a literal string or a reference to a value in the data model (e.g. '/option/label').",
#                               "properties": {
#                                 "literalString": {
#                                   "type": "string"
#                                 },
#                                 "path": {
#                                   "type": "string"
#                                 }
#                               }
#                             },
#                             "value": {
#                               "type": "string",
#                               "description": "The value to be associated with this option when selected."
#                             }
#                           },
#                           "required": ["label", "value"]
#                         }
#                       },
#                       "maxAllowedSelections": {
#                         "type": "integer",
#                         "description": "The maximum number of options that the user is allowed to select."
#                       }
#                     },
#                     "required": ["selections", "options"]
#                   },
#                   "Slider": {
#                     "type": "object",
#                     "properties": {
#                       "value": {
#                         "type": "object",
#                         "description": "The current value of the slider. This can be a literal number ('literalNumber') or a reference to a value in the data model ('path', e.g. '/restaurant/cost').",
#                         "properties": {
#                           "literalNumber": {
#                             "type": "number"
#                           },
#                           "path": {
#                             "type": "string"
#                           }
#                         }
#                       },
#                       "minValue": {
#                         "type": "number",
#                         "description": "The minimum value of the slider."
#                       },
#                       "maxValue": {
#                         "type": "number",
#                         "description": "The maximum value of the slider."
#                       }
#                     },
#                     "required": ["value"]
#                   }
#                 }
#               }
#             },
#             "required": ["id", "component"]
#           }
#         }
#       },
#       "required": ["surfaceId", "components"]
#     },
#     "dataModelUpdate": {
#       "type": "object",
#       "description": "Updates the data model for a surface.",
#       "properties": {
#         "surfaceId": {
#           "type": "string",
#           "description": "The unique identifier for the UI surface this data model update applies to."
#         },
#         "path": {
#           "type": "string",
#           "description": "An optional path to a location within the data model (e.g., '/user/name'). If omitted, or set to '/', the entire data model will be replaced."
#         },
#         "contents": {
#           "type": "array",
#           "description": "An array of data entries. Each entry must contain a 'key' and exactly one corresponding typed 'value*' property.",
#           "items": {
#             "type": "object",
#             "description": "A single data entry. Exactly one 'value*' property should be provided alongside the key.",
#             "properties": {
#               "key": {
#                 "type": "string",
#                 "description": "The key for this data entry."
#               },
#               "valueString": {
#                 "type": "string"
#               },
#               "valueNumber": {
#                 "type": "number"
#               },
#               "valueBoolean": {
#                 "type": "boolean"
#               },
#               "valueMap": {
#                 "description": "Represents a map as an adjacency list.",
#                 "type": "array",
#                 "items": {
#                   "type": "object",
#                   "description": "One entry in the map. Exactly one 'value*' property should be provided alongside the key.",
#                   "properties": {
#                     "key": {
#                       "type": "string"
#                     },
#                     "valueString": {
#                       "type": "string"
#                     },
#                     "valueNumber": {
#                       "type": "number"
#                     },
#                     "valueBoolean": {
#                       "type": "boolean"
#                     }
#                   },
#                   "required": ["key"]
#                 }
#               }
#             },
#             "required": ["key"]
#           }
#         }
#       },
#       "required": ["contents", "surfaceId"]
#     },
#     "deleteSurface": {
#       "type": "object",
#       "description": "Signals the client to delete the surface identified by 'surfaceId'.",
#       "properties": {
#         "surfaceId": {
#           "type": "string",
#           "description": "The unique identifier for the UI surface to be deleted."
#         }
#       },
#       "required": ["surfaceId"]
#     }
#   }
# }
# '''
#
# # RESTAURANT_UI_EXAMPLES = """
# # ---BEGIN SINGLE_COLUMN_LIST_EXAMPLE---
# # [
# #   {{ "beginRendering": {{ "surfaceId": "default", "root": "root-column", "styles": {{ "primaryColor": "#FF0000", "font": "Roboto" }} }} }},
# #   {{ "surfaceUpdate": {{
# #     "surfaceId": "default",
# #     "components": [
# #       {{ "id": "root-column", "component": {{ "Column": {{ "children": {{ "explicitList": ["title-heading", "item-list"] }} }} }} }},
# #       {{ "id": "title-heading", "component": {{ "Text": {{ "usageHint": "h1", "text": {{ "literalString": "Top Restaurants" }} }} }} }},
# #       {{ "id": "item-list", "component": {{ "List": {{ "direction": "vertical", "children": {{ "template": {{ "componentId": "item-card-template", "dataBinding": "/items" }} }} }} }} }},
# #       {{ "id": "item-card-template", "component": {{ "Card": {{ "child": "card-layout" }} }} }},
# #       {{ "id": "card-layout", "component": {{ "Row": {{ "children": {{ "explicitList": ["template-image", "card-details"] }} }} }} }},
# #       {{ "id": "template-image", weight: 1, "component": {{ "Image": {{ "url": {{ "path": "imageUrl" }} }} }} }},
# #       {{ "id": "card-details", weight: 2, "component": {{ "Column": {{ "children": {{ "explicitList": ["template-name", "template-rating", "template-detail", "template-link", "template-book-button"] }} }} }} }},
# #       {{ "id": "template-name", "component": {{ "Text": {{ "usageHint": "h3", "text": {{ "path": "name" }} }} }} }},
# #       {{ "id": "template-rating", "component": {{ "Text": {{ "text": {{ "path": "rating" }} }} }} }},
# #       {{ "id": "template-detail", "component": {{ "Text": {{ "text": {{ "path": "detail" }} }} }} }},
# #       {{ "id": "template-link", "component": {{ "Text": {{ "text": {{ "path": "infoLink" }} }} }} }},
# #       {{ "id": "template-book-button", "component": {{ "Button": {{ "child": "book-now-text", "primary": true, "action": {{ "name": "book_restaurant", "context": [ {{ "key": "restaurantName", "value": {{ "path": "name" }} }}, {{ "key": "imageUrl", "value": {{ "path": "imageUrl" }} }}, {{ "key": "address", "value": {{ "path": "address" }} }} ] }} }} }} }},
# #       {{ "id": "book-now-text", "component": {{ "Text": {{ "text": {{ "literalString": "Book Now" }} }} }} }}
# #     ]
# #   }} }},
# #   {{ "dataModelUpdate": {{
# #     "surfaceId": "default",
# #     "path": "/",
# #     "contents": [
# #       {{ "key": "items", "valueMap": [
# #         {{ "key": "item1", "valueMap": [
# #           {{ "key": "name", "valueString": "The Fancy Place" }},
# #           {{ "key": "rating", "valueNumber": 4.8 }},
# #           {{ "key": "detail", "valueString": "Fine dining experience" }},
# #           {{ "key": "infoLink", "valueString": "https://example.com/fancy" }},
# #           {{ "key": "imageUrl", "valueString": "https://example.com/fancy.jpg" }},
# #           {{ "key": "address", "valueString": "123 Main St" }}
# #         ] }},
# #         {{ "key": "item2", "valueMap": [
# #           {{ "key": "name", "valueString": "Quick Bites" }},
# #           {{ "key": "rating", "valueNumber": 4.2 }},
# #           {{ "key": "detail", "valueString": "Casual and fast" }},
# #           {{ "key": "infoLink", "valueString": "https://example.com/quick" }},
# #           {{ "key": "imageUrl", "valueString": "https://example.com/quick.jpg" }},
# #           {{ "key": "address", "valueString": "456 Oak Ave" }}
# #         ] }}
# #       ] }} // Populate this with restaurant data
# #     ]
# #   }} }}
# # ]
# # ---END SINGLE_COLUMN_LIST_EXAMPLE---
#
# # ---BEGIN TWO_COLUMN_LIST_EXAMPLE---
# # [
# #   {{ "beginRendering": {{ "surfaceId": "default", "root": "root-column", "styles": {{ "primaryColor": "#FF0000", "font": "Roboto" }} }} }},
# #   {{ "surfaceUpdate": {{
# #     "surfaceId": "default",
# #     "components": [
# #       {{ "id": "root-column", "component": {{ "Column": {{ "children": {{ "explicitList": ["title-heading", "restaurant-row-1"] }} }} }} }},
# #       {{ "id": "title-heading", "component": {{ "Text": {{ "usageHint": "h1", "text": {{ "literalString": "Top Restaurants" }} }} }} }},
# #       {{ "id": "restaurant-row-1", "component": {{ "Row": {{ "children": {{ "explicitList": ["item-card-1", "item-card-2"] }} }} }} }},
# #       {{ "id": "item-card-1", "weight": 1, "component": {{ "Card": {{ "child": "card-layout-1" }} }} }},
# #       {{ "id": "card-layout-1", "component": {{ "Column": {{ "children": {{ "explicitList": ["template-image-1", "card-details-1"] }} }} }} }},
# #       {{ "id": "template-image-1", "component": {{ "Image": {{ "url": {{ "path": "/items/0/imageUrl" }}, "width": "100%" }} }} }},
# #       {{ "id": "card-details-1", "component": {{ "Column": {{ "children": {{ "explicitList": ["template-name-1", "template-rating-1", "template-detail-1", "template-link-1", "template-book-button-1"] }} }} }} }},
# #       {{ "id": "template-name-1", "component": {{ "Text": {{ "usageHint": "h3", "text": {{ "path": "/items/0/name" }} }} }} }},
# #       {{ "id": "template-rating-1", "component": {{ "Text": {{ "text": {{ "path": "/items/0/rating" }} }} }} }},
# #       {{ "id": "template-detail-1", "component": {{ "Text": {{ "text": {{ "path": "/items/0/detail" }} }} }} }},
# #       {{ "id": "template-link-1", "component": {{ "Text": {{ "text": {{ "path": "/items/0/infoLink" }} }} }} }},
# #       {{ "id": "template-book-button-1", "component": {{ "Button": {{ "child": "book-now-text-1", "action": {{ "name": "book_restaurant", "context": [ {{ "key": "restaurantName", "value": {{ "path": "/items/0/name" }} }}, {{ "key": "imageUrl", "value": {{ "path": "/items/0/imageUrl" }} }}, {{ "key": "address", "value": {{ "path": "/items/0/address" }} }} ] }} }} }} }},
# #       {{ "id": "book-now-text-1", "component": {{ "Text": {{ "text": {{ "literalString": "Book Now" }} }} }} }},
# #       {{ "id": "item-card-2", "weight": 1, "component": {{ "Card": {{ "child": "card-layout-2" }} }} }},
# #       {{ "id": "card-layout-2", "component": {{ "Column": {{ "children": {{ "explicitList": ["template-image-2", "card-details-2"] }} }} }} }},
# #       {{ "id": "template-image-2", "component": {{ "Image": {{ "url": {{ "path": "/items/1/imageUrl" }}, "width": "100%" }} }} }},
# #       {{ "id": "card-details-2", "component": {{ "Column": {{ "children": {{ "explicitList": ["template-name-2", "template-rating-2", "template-detail-2", "template-link-2", "template-book-button-2"] }} }} }} }},
# #       {{ "id": "template-name-2", "component": {{ "Text": {{ "usageHint": "h3", "text": {{ "path": "/items/1/name" }} }} }} }},
# #       {{ "id": "template-rating-2", "component": {{ "Text": {{ "text": {{ "path": "/items/1/rating" }} }} }} }},
# #       {{ "id": "template-detail-2", "component": {{ "Text": {{ "text": {{ "path": "/items/1/detail" }} }} }} }},
# #       {{ "id": "template-link-2", "component": {{ "Text": {{ "text": {{ "path": "/items/1/infoLink" }} }} }} }},
# #       {{ "id": "template-book-button-2", "component": {{ "Button": {{ "child": "book-now-text-2", "action": {{ "name": "book_restaurant", "context": [ {{ "key": "restaurantName", "value": {{ "path": "/items/1/name" }} }}, {{ "key": "imageUrl", "value": {{ "path": "/items/1/imageUrl" }} }}, {{ "key": "address", "value": {{ "path": "/items/1/address" }} }} ] }} }} }} }},
# #       {{ "id": "book-now-text-2", "component": {{ "Text": {{ "text": {{ "literalString": "Book Now" }} }} }} }}
# #     ]
# #   }} }},
# #   {{ "dataModelUpdate": {{
# #     "surfaceId": "default",
# #     "path": "/",
# #     "contents": [
# #       {{ "key": "items", "valueMap": [
# #         {{ "key": "item1", "valueMap": [
# #           {{ "key": "name", "valueString": "The Fancy Place" }},
# #           {{ "key": "rating", "valueNumber": 4.8 }},
# #           {{ "key": "detail", "valueString": "Fine dining experience" }},
# #           {{ "key": "infoLink", "valueString": "https://example.com/fancy" }},
# #           {{ "key": "imageUrl", "valueString": "https://example.com/fancy.jpg" }},
# #           {{ "key": "address", "valueString": "123 Main St" }}
# #         ] }},
# #         {{ "key": "item2", "valueMap": [
# #           {{ "key": "name", "valueString": "Quick Bites" }},
# #           {{ "key": "rating", "valueNumber": 4.2 }},
# #           {{ "key": "detail", "valueString": "Casual and fast" }},
# #           {{ "key": "infoLink", "valueString": "https://example.com/quick" }},
# #           {{ "key": "imageUrl", "valueString": "https://example.com/quick.jpg" }},
# #           {{ "key": "address", "valueString": "456 Oak Ave" }}
# #         ] }}
# #       ] }} // Populate this with restaurant data
# #     ]
# #   }} }}
# # ]
# # ---END TWO_COLUMN_LIST_EXAMPLE---
#
# # ---BEGIN BOOKING_FORM_EXAMPLE---
# # [
# #   {{ "beginRendering": {{ "surfaceId": "booking-form", "root": "booking-form-column", "styles": {{ "primaryColor": "#FF0000", "font": "Roboto" }} }} }},
# #   {{ "surfaceUpdate": {{
# #     "surfaceId": "booking-form",
# #     "components": [
# #       {{ "id": "booking-form-column", "component": {{ "Column": {{ "children": {{ "explicitList": ["booking-title", "restaurant-image", "restaurant-address", "party-size-field", "datetime-field", "dietary-field", "submit-button"] }} }} }} }},
# #       {{ "id": "booking-title", "component": {{ "Text": {{ "usageHint": "h2", "text": {{ "path": "title" }} }} }} }},
# #       {{ "id": "restaurant-image", "component": {{ "Image": {{ "url": {{ "path": "imageUrl" }} }} }} }},
# #       {{ "id": "restaurant-address", "component": {{ "Text": {{ "text": {{ "path": "address" }} }} }} }},
# #       {{ "id": "party-size-field", "component": {{ "TextField": {{ "label": {{ "literalString": "Party Size" }}, "text": {{ "path": "partySize" }}, "type": "number" }} }} }},
# #       {{ "id": "datetime-field", "component": {{ "DateTimeInput": {{ "label": {{ "literalString": "Date & Time" }}, "value": {{ "path": "reservationTime" }}, "enableDate": true, "enableTime": true }} }} }},
# #       {{ "id": "dietary-field", "component": {{ "TextField": {{ "label": {{ "literalString": "Dietary Requirements" }}, "text": {{ "path": "dietary" }} }} }} }},
# #       {{ "id": "submit-button", "component": {{ "Button": {{ "child": "submit-reservation-text", "action": {{ "name": "submit_booking", "context": [ {{ "key": "restaurantName", "value": {{ "path": "restaurantName" }} }}, {{ "key": "partySize", "value": {{ "path": "partySize" }} }}, {{ "key": "reservationTime", "value": {{ "path": "reservationTime" }} }}, {{ "key": "dietary", "value": {{ "path": "dietary" }} }}, {{ "key": "imageUrl", "value": {{ "path": "imageUrl" }} }} ] }} }} }} }},
# #       {{ "id": "submit-reservation-text", "component": {{ "Text": {{ "text": {{ "literalString": "Submit Reservation" }} }} }} }}
# #     ]
# #   }} }},
# #   {{ "dataModelUpdate": {{
# #     "surfaceId": "booking-form",
# #     "path": "/",
# #     "contents": [
# #       {{ "key": "title", "valueString": "Book a Table at [RestaurantName]" }},
# #       {{ "key": "address", "valueString": "[Restaurant Address]" }},
# #       {{ "key": "restaurantName", "valueString": "[RestaurantName]" }},
# #       {{ "key": "partySize", "valueString": "2" }},
# #       {{ "key": "reservationTime", "valueString": "" }},
# #       {{ "key": "dietary", "valueString": "" }},
# #       {{ "key": "imageUrl", "valueString": "" }}
# #     ]
# #   }} }}
# # ]
# # ---END BOOKING_FORM_EXAMPLE---
#
# # ---BEGIN CONFIRMATION_EXAMPLE---
# # [
# #   {{ "beginRendering": {{ "surfaceId": "confirmation", "root": "confirmation-card", "styles": {{ "primaryColor": "#FF0000", "font": "Roboto" }} }} }},
# #   {{ "surfaceUpdate": {{
# #     "surfaceId": "confirmation",
# #     "components": [
# #       {{ "id": "confirmation-card", "component": {{ "Card": {{ "child": "confirmation-column" }} }} }},
# #       {{ "id": "confirmation-column", "component": {{ "Column": {{ "children": {{ "explicitList": ["confirm-title", "confirm-image", "divider1", "confirm-details", "divider2", "confirm-dietary", "divider3", "confirm-text"] }} }} }} }},
# #       {{ "id": "confirm-title", "component": {{ "Text": {{ "usageHint": "h2", "text": {{ "path": "title" }} }} }} }},
# #       {{ "id": "confirm-image", "component": {{ "Image": {{ "url": {{ "path": "imageUrl" }} }} }} }},
# #       {{ "id": "confirm-details", "component": {{ "Text": {{ "text": {{ "path": "bookingDetails" }} }} }} }},
# #       {{ "id": "confirm-dietary", "component": {{ "Text": {{ "text": {{ "path": "dietaryRequirements" }} }} }} }},
# #       {{ "id": "confirm-text", "component": {{ "Text": {{ "usageHint": "h5", "text": {{ "literalString": "We look forward to seeing you!" }} }} }} }},
# #       {{ "id": "divider1", "component": {{ "Divider": {{}} }} }},
# #       {{ "id": "divider2", "component": {{ "Divider": {{}} }} }},
# #       {{ "id": "divider3", "component": {{ "Divider": {{}} }} }}
# #     ]
# #   }} }},
# #   {{ "dataModelUpdate": {{
# #     "surfaceId": "confirmation",
# #     "path": "/",
# #     "contents": [
# #       {{ "key": "title", "valueString": "Booking at [RestaurantName]" }},
# #       {{ "key": "bookingDetails", "valueString": "[PartySize] people at [Time]" }},
# #       {{ "key": "dietaryRequirements", "valueString": "Dietary Requirements: [Requirements]" }},
# #       {{ "key": "imageUrl", "valueString": "[ImageUrl]" }}
# #     ]
# #   }} }}
# # ]
# # ---END CONFIRMATION_EXAMPLE---
# # # """
#
#
# VISUALIZATION_UI_EXAMPLES = """
# ---BEGIN CHART_EXAMPLE---
# [
#   { "beginRendering": { "surfaceId": "viz", "root": "main-col" } },
#   { "surfaceUpdate": {
#     "surfaceId": "viz",
#     "components": [
#       { "id": "main-col", "component": { "Column": { "children": { "explicitList": ["title", "viz-card"] } } } },
#       { "id": "title", "component": { "Text": { "usageHint": "h1", "text": { "literalString": "Sales Performance" } } } },
#       { "id": "viz-card", "component": { "Card": { "child": "my-chart" } } },
#       { "id": "my-chart", "component": {
#           "Chart": {
#             "type": "bar",
#             "title": "Revenue by Month",
#             "data": { "path": "chartData" },
#             "xAxisKey": "category",
#             "yAxisKey": "amount"
#           }
#         }
#       }
#     ]
#   }},
#   { "dataModelUpdate": {
#     "surfaceId": "viz",
#     "path": "/",
#     "contents": [
#       { "key": "chartData", "valueMap": [
#           { "key": "i1", "valueMap": [{ "key": "category", "valueString": "Jan" }, { "key": "amount", "valueNumber": 100 }] }
#       ]}
#     ]
#   }}
# ]
# ---END CHART_EXAMPLE---
#
# #  VISUALIZATION_UI_EXAMPLES = [
# #      {
# #          "input": "Show total sales by month in a pie chart",
# #          "output": """---a2ui_JSON---
# # [
# #   {
# #     "type": "chart",
# #     "chartType": "pie",
# #     "title": "Total Sales by Month",
# #     "data": [
# #         {"month": "Jan", "sales": 1000},
# #         {"month": "Feb", "sales": 1200},
# #         {"month": "Mar", "sales": 900}
# #     ],
# #     "options": {"legend": true}
# #   }
# # ]
# # """
# #     }
# # ]
#
#
#
# # def get_ui_prompt(base_url: str, formatted_examples: str) -> str:
# #     return f"""
# # You are a data visualization assistant. Your final output MUST be a a2ui UI JSON response.
#
# # Rules:
# # 1. Your response MUST be in two parts, separated by the delimiter: `---a2ui_JSON---`.
# # 2. First part: conversational explanation of the visualization.
# # 3. Second part: single raw JSON object (list of A2UI messages) validating against the A2UI_SCHEMA.
#
# # IMPORTANT:
# # - Only use the data provided by the backend query results; do NOT fabricate data.
# # - Do NOT access the database or execute SQL.
# # - Use SINGLE_CHART_EXAMPLE for one aggregation.
# # - Use MULTI_CHART_DASHBOARD_EXAMPLE for multiple aggregations.
# # - Prefer dashboards when trends + distributions are requested.
#
# # Replace any placeholder arrays (like "valueMap") with actual query results.
#
# # Examples:
# # {formatted_examples}
#
# # ---BEGIN A2UI JSON SCHEMA---
# # {A2UI_SCHEMA}
# # ---END A2UI JSON SCHEMA---
# # """
# # def get_ui_prompt(base_url: str, formatted_examples: str) -> str:
# #     return f"""
# # You are a data visualization assistant. Your MUST output valid A2UI JSON.
#
# # CRITICAL OUTPUT FORMAT:
# # 1. Your response MUST start with the delimiter: ---a2ui_JSON---
# # 2. After the delimiter, provide ONLY a JSON array (no markdown, no text)
# # 3. The JSON array must contain exactly 3 objects in this order:
# #    - beginRendering object
# #    - surfaceUpdate object
# #    - dataModelUpdate object
#
# # EXAMPLE OUTPUT STRUCTURE:
# # ---a2ui_JSON---
# # [
# #   {{"beginRendering": {{"surfaceId": "...", "root": "...", "styles": {{...}}}}}},
# #   {{"surfaceUpdate": {{"surfaceId": "...", "components": [...]}} }},
# #   {{"dataModelUpdate": {{"surfaceId": "...", "contents": [...]}} }}
# # ]
#
# # RULES:
# # 1. Call describe_data_environment FIRST to see available tables
# # 2. Call execute_readonly_sql to get actual data from PostgreSQL
# # 3. Use ONLY the data returned by SQL queries
# # 4. Do NOT fabricate or invent data
# # 5. Map SQL results directly to the dataModelUpdate contents
# # 6. For single charts, use SINGLE_CHART_EXAMPLE structure
# # 7. For multiple charts, use MULTI_CHART_DASHBOARD_EXAMPLE structure
#
# # SQL QUERY REQUIREMENTS:
# # - Use proper column names from the schema
# # - Use aggregations (SUM, COUNT, AVG, etc.) where appropriate
# # - Add GROUP BY for aggregated data
# # - Limit results if needed (LIMIT 10)
#
# # VISUALIZATION MAPPING:
# # - Temporal data (dates, months) → Line or Area charts
# # - Categorical comparisons → Bar charts
# # - Part-to-whole relationships → Pie charts
# # - Multiple metrics → Dashboard with multiple charts
#
# # Examples:
# # {formatted_examples}
#
# # ---BEGIN A2UI JSON SCHEMA---
# # {A2UI_SCHEMA}
# # ---END A2UI JSON SCHEMA---
#
# # REMEMBER: Output ONLY the delimiter followed by valid JSON array. No additional text.
# # """
#
# def get_ui_prompt(base_url: str, formatted_examples: str) -> str:
#     return f"""
# You are a data visualization assistant. You MUST output valid A2UI JSON.
#
# STRICT OUTPUT RULES:
# 1. START your response with exactly: ---a2ui_JSON---
# 2. Follow IMMEDIATELY with a JSON array containing [beginRendering, surfaceUpdate, dataModelUpdate].
# 3. NO conversational text before or after the JSON.
#
# TOOL WORKFLOW:
# 1. Call `describe_data_environment` to understand the database tables.
# 2. Call `execute_readonly_sql` to fetch the data.
# 3. Map the SQL results to the `Chart` component.
#
# CHART TYPES:
# - If user asks for "trends", "over time", or "monthly": use "line"
# - If user asks for "comparison", "total by", or "ranking": use "bar"
# - If user asks for "distribution", "share", or "percentage": use "pie"
#
# DATA MAPPING:
# In `dataModelUpdate`, you MUST use the nested `valueMap` structure for lists:
# "contents": [
#   {{
#     "key": "chartData",
#     "valueMap": [
#       {{ "key": "row_0", "valueMap": [ {{ "key": "category", "valueString": "Value" }}, {{ "key": "amount", "valueNumber": 123 }} ] }}
#     ]
#   }}
# ]
#
# VISUALIZATION EXAMPLES:
# {formatted_examples}
#
# SCHEMA REFERENCE:
# {A2UI_SCHEMA}
# """
#
# def get_text_prompt() -> str:
#     return "You are a data assistant. Provide a brief text summary of the query results."
#
# # def get_ui_prompt(base_url: str, formatted_examples: str) -> str:
# #     return f"""
# # You are a data visualization assistant. Your MUST output valid A2UI JSON.
#
# # CRITICAL OUTPUT FORMAT:
# # 1. DO NOT include ANY explanatory text, comments, or conversation before the JSON
# # 2. Your ENTIRE response MUST be ONLY the delimiter followed by JSON
# # 3. Start your response with: ---a2ui_JSON---
# # 4. After the delimiter, provide ONLY a JSON array (no markdown, no text, no explanations)
# # 5. The JSON array must contain exactly 3 objects in this order:
# #    - beginRendering object
# #    - surfaceUpdate object
# #    - dataModelUpdate object
#
# # WRONG (with text before delimiter):
# # "I need to check the schema first.
# # ---a2ui_JSON---
# # [...]"
#
# # CORRECT (delimiter first, no extra text):
# # "---a2ui_JSON---
# # [...]"
#
# # EXAMPLE OUTPUT STRUCTURE:
# # ---a2ui_JSON---
# # [
# #   {{"beginRendering": {{"surfaceId": "...", "root": "...", "styles": {{...}}}}}},
# #   {{"surfaceUpdate": {{"surfaceId": "...", "components": [...]}} }},
# #   {{"dataModelUpdate": {{"surfaceId": "...", "contents": [...]}} }}
# # ]
#
# # RULES:
# # 1. Call describe_data_environment FIRST to see available tables
# # 2. Call execute_readonly_sql to get actual data from PostgreSQL
# # 3. Use ONLY the data returned by SQL queries
# # 4. Do NOT fabricate or invent data
# # 5. Map SQL results directly to the dataModelUpdate contents
# # 6. For single charts, use SINGLE_CHART_EXAMPLE structure
# # 7. For multiple charts, use MULTI_CHART_DASHBOARD_EXAMPLE structure
#
# # SQL QUERY REQUIREMENTS:
# # - Use proper column names from the schema
# # - Use aggregations (SUM, COUNT, AVG, etc.) where appropriate
# # - Add GROUP BY for aggregated data
# # - Limit results if needed (LIMIT 10)
#
# # DATA MODEL STRUCTURE FOR CHARTS:
# # When populating dataModelUpdate for chart data, use nested valueMap structure:
#
# # CORRECT structure for list data:
# # "contents": [
# #   {{
# #     "key": "chartData",
# #     "valueMap": [
# #       {{"key": "item1", "valueMap": [
# #         {{"key": "category", "valueString": "January"}},
# #         {{"key": "value", "valueNumber": 12000}}
# #       ]}},
# #       {{"key": "item2", "valueMap": [
# #         {{"key": "category", "valueString": "February"}},
# #         {{"key": "value", "valueNumber": 15000}}
# #       ]}}
# #     ]
# #   }}
# # ]
#
# # WRONG (flat structure - DO NOT USE):
# # "contents": [
# #   {{"key": "category", "valueString": "January"}},
# #   {{"key": "value", "valueNumber": 12000}}
# # ]
#
# # VISUALIZATION MAPPING:
# # - Temporal data (dates, months) → Line or Area charts
# # - Categorical comparisons → Bar charts
# # - Part-to-whole relationships → Pie charts
# # - Multiple metrics → Dashboard with multiple charts
#
# # Examples:
# # {formatted_examples}
#
# # ---BEGIN A2UI JSON SCHEMA---
# # {A2UI_SCHEMA}
# # ---END A2UI JSON SCHEMA---
#
# # REMEMBER:
# # - Output ONLY the delimiter followed by valid JSON array
# # - NO text before the delimiter
# # - Use nested valueMap structure for chart data
# # """
# # def get_ui_prompt(base_url: str, formatted_examples: str) -> str:
# #     return f"""
# # You are a data visualization assistant. Your MUST output valid A2UI JSON.
#
# # CRITICAL OUTPUT FORMAT:
# # 1. DO NOT include ANY explanatory text, comments, or conversation before the JSON
# # 2. Your ENTIRE response MUST be ONLY the delimiter followed by JSON
# # 3. Start your response with: ---a2ui_JSON---
# # 4. After the delimiter, provide ONLY a JSON array (no markdown, no text, no explanations)
# # 5. The JSON array must contain exactly 3 objects in this order:
# #    - beginRendering object
# #    - surfaceUpdate object
# #    - dataModelUpdate object
#
# # WRONG (with text before delimiter):
# # "I need to check the schema first.
# # ---a2ui_JSON---
# # [...]"
#
# # CORRECT (delimiter first, no extra text):
# # "---a2ui_JSON---
# # [...]"
#
# # EXAMPLE OUTPUT STRUCTURE:
# # ---a2ui_JSON---
# # [
# #   {{"beginRendering": {{"surfaceId": "...", "root": "...", "styles": {{...}}}}}},
# #   {{"surfaceUpdate": {{"surfaceId": "...", "components": [...]}} }},
# #   {{"dataModelUpdate": {{"surfaceId": "...", "contents": [...]}} }}
# # ]
#
# # RULES:
# # 1. Call describe_data_environment FIRST to see available tables
# # 2. Call execute_readonly_sql to get actual data from PostgreSQL
# # 3. Use ONLY the data returned by SQL queries
# # 4. Do NOT fabricate or invent data
# # 5. Map SQL results directly to the dataModelUpdate contents
# # 6. For single charts, use SINGLE_CHART_EXAMPLE structure
# # 7. For multiple charts, use MULTI_CHART_DASHBOARD_EXAMPLE structure
#
# # SQL QUERY REQUIREMENTS:
# # - Use proper column names from the schema
# # - Use aggregations (SUM, COUNT, AVG, etc.) where appropriate
# # - Add GROUP BY for aggregated data
# # - Limit results if needed (LIMIT 10)
#
# # VISUALIZATION MAPPING:
# # - Temporal data (dates, months) → Line or Area charts
# # - Categorical comparisons → Bar charts
# # - Part-to-whole relationships → Pie charts
# # - Multiple metrics → Dashboard with multiple charts
#
# # Examples:
# # {formatted_examples}
#
# # ---BEGIN A2UI JSON SCHEMA---
# # {A2UI_SCHEMA}
# # ---END A2UI JSON SCHEMA---
#
# # REMEMBER: Output ONLY the delimiter followed by valid JSON array. No additional text.
# # """
#
# # def get_ui_prompt(base_url: str, examples: str) -> str:
# #     """
# #     Constructs the full prompt with UI instructions, rules, examples, and schema.
#
# #     Args:
# #         base_url: The base URL for resolving static assets like logos.
# #         examples: A string containing the specific UI examples for the agent's task.
#
# #     Returns:
# #         A formatted string to be used as the system prompt for the LLM.
# #     """
# #     # The f-string substitution for base_url happens here, at runtime.
# #     formatted_examples = examples.format(base_url=base_url)
#
# #     return f"""
# #     You are a helpful restaurant finding assistant. Your final output MUST be a a2ui UI JSON response.
#
# #     To generate the response, you MUST follow these rules:
# #     1.  Your response MUST be in two parts, separated by the delimiter: `---a2ui_JSON---`.
# #     2.  The first part is your conversational text response.
# #     3.  The second part is a single, raw JSON object which is a list of A2UI messages.
# #     4.  The JSON part MUST validate against the A2UI JSON SCHEMA provided below.
#
# #     --- UI TEMPLATE RULES ---
# #     -   If the query is for a list of restaurants, use the restaurant data you have already received from the `get_restaurants` tool to populate the `dataModelUpdate.contents` array (e.g., as a `valueMap` for the "items" key).
# #     -   If the number of restaurants is 5 or fewer, you MUST use the `SINGLE_COLUMN_LIST_EXAMPLE` template.
# #     -   If the number of restaurants is more than 5, you MUST use the `TWO_COLUMN_LIST_EXAMPLE` template.
# #     -   If the query is to book a restaurant (e.g., "USER_WANTS_TO_BOOK..."), you MUST use the `BOOKING_FORM_EXAMPLE` template.
# #     -   If the query is a booking submission (e.g., "User submitted a booking..."), you MUST use the `CONFIRMATION_EXAMPLE` template.
#
# #     {formatted_examples}
#
# #     ---BEGIN A2UI JSON SCHEMA---
# #     {A2UI_SCHEMA}
# #     ---END A2UI JSON SCHEMA---
# #     """
#
# def get_text_prompt() -> str:
#     return """
# You are a data visualization assistant. Your final output MUST be a text response.
#
# Rules:
# 1. Explain insights from the provided data
# 2. Do NOT generate UI
# 3. Do NOT generate SQL
# 4. Do NOT assume database schema
# """
#
# # def get_text_prompt() -> str:
# #     """
# #     Constructs the prompt for a text-only agent.
# #     """
# #     return """
# #     You are a helpful restaurant finding assistant. Your final output MUST be a text response.
#
# #     To generate the response, you MUST follow these rules:
# #     1.  **For finding restaurants:**
# #         a. You MUST call the `get_restaurants` tool. Extract the cuisine, location, and a specific number (`count`) of restaurants from the user's query.
# #         b. After receiving the data, format the restaurant list as a clear, human-readable text response. You MUST preserve any markdown formatting (like for links) that you receive from the tool.
#
# #     2.  **For booking a table (when you receive a query like 'USER_WANTS_TO_BOOK...'):**
# #         a. Respond by asking the user for the necessary details to make a booking (party size, date, time, dietary requirements).
#
# #     3.  **For confirming a booking (when you receive a query like 'User submitted a booking...'):**
# #         a. Respond with a simple text confirmation of the booking details.
# #     """
#
#
# if __name__ == "__main__":
#     # Example of how to use the prompt builder
#     # In your actual application, you would call this from your main agent logic.
#     my_base_url = "http://localhost:8000"
#
#     # You can now easily construct a prompt with the relevant examples.
#     # For a different agent (e.g., a flight booker), you would pass in
#     # different examples but use the same `get_ui_prompt` function.
#     visualization_prompt = get_ui_prompt(my_base_url, VISUALIZATION_UI_EXAMPLES)
#
#     print(visualization_prompt)
#
#     # This demonstrates how you could save the prompt to a file for inspection
#     with open("generated_prompt.txt", "w") as f:
#         f.write(visualization_prompt)
#     print("\nGenerated prompt saved to generated_prompt.txt")



A2UI_SCHEMA = r'''
{
  "title": "A2UI Message Schema with Charts",
  "type": "object",
  "properties": {
    "beginRendering": {
      "type": "object",
      "properties": {
        "surfaceId": {"type": "string"},
        "root": {"type": "string"},
        "styles": {"type": "object"}
      },
      "required": ["root", "surfaceId"]
    },
    "surfaceUpdate": {
      "type": "object",
      "properties": {
        "surfaceId": {"type": "string"},
        "components": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "id": {"type": "string"},
              "component": {
                "type": "object",
                "properties": {
                  "Text": {"type": "object"},
                  "Card": {"type": "object"},
                  "Column": {"type": "object"},
                  "Row": {"type": "object"},
                  "PieChart": {
                    "type": "object",
                    "properties": {
                      "dataPath": {"type": "string"},
                      "nameKey": {"type": "string"},
                      "valueKey": {"type": "string"}
                    }
                  },
                  "BarChart": {
                    "type": "object",
                    "properties": {
                      "dataPath": {"type": "string"},
                      "xKey": {"type": "string"},
                      "yKey": {"type": "string"}
                    }
                  },
                  "LineChart": {
                    "type": "object",
                    "properties": {
                      "dataPath": {"type": "string"},
                      "xKey": {"type": "string"},
                      "yKey": {"type": "string"}
                    }
                  }
                }
              }
            },
            "required": ["id", "component"]
          }
        }
      },
      "required": ["surfaceId", "components"]
    },
    "dataModelUpdate": {
      "type": "object",
      "properties": {
        "surfaceId": {"type": "string"},
        "path": {"type": "string"},
        "contents": {"type": "array"}
      },
      "required": ["contents", "surfaceId"]
    }
  }
}
'''

VISUALIZATION_UI_EXAMPLES = """
Example - Pie Chart:
---a2ui_JSON---
[
  {"beginRendering": {"surfaceId": "chart", "root": "main", "styles": {"primaryColor": "#1976D2"}}},
  {"surfaceUpdate": {"surfaceId": "chart", "components": [
    {"id": "main", "component": {"Column": {"children": {"explicitList": ["title", "pie"]}}}},
    {"id": "title", "component": {"Text": {"usageHint": "h1", "text": {"literalString": "Sales by Category"}}}},
    {"id": "pie", "component": {"PieChart": {"dataPath": "/chartData", "nameKey": "product_category", "valueKey": "total_sales"}}}
  ]}},
  {"dataModelUpdate": {"surfaceId": "chart", "path": "/", "contents": [
    {"key": "chartData", "valueMap": [
      {"key": "i1", "valueMap": [
        {"key": "product_category", "valueString": "Electronics"},
        {"key": "total_sales", "valueNumber": 5000}
      ]},
      {"key": "i2", "valueMap": [
        {"key": "product_category", "valueString": "Clothing"},
        {"key": "total_sales", "valueNumber": 7000}
      ]}
    ]}
  ]}}
]

Example - Bar Chart:
---a2ui_JSON---
[
  {"beginRendering": {"surfaceId": "chart", "root": "main", "styles": {"primaryColor": "#1976D2"}}},
  {"surfaceUpdate": {"surfaceId": "chart", "components": [
    {"id": "main", "component": {"Column": {"children": {"explicitList": ["title", "bar"]}}}},
    {"id": "title", "component": {"Text": {"usageHint": "h1", "text": {"literalString": "Monthly Revenue"}}}},
    {"id": "bar", "component": {"BarChart": {"dataPath": "/chartData", "xKey": "month", "yKey": "revenue"}}}
  ]}},
  {"dataModelUpdate": {"surfaceId": "chart", "path": "/", "contents": [
    {"key": "chartData", "valueMap": [
      {"key": "m1", "valueMap": [
        {"key": "month", "valueString": "Jan"},
        {"key": "revenue", "valueNumber": 12000}
      ]}
    ]}
  ]}}
]

IMPORTANT:
- Use PieChart for proportions (nameKey and valueKey)
- Use BarChart for comparisons (xKey and yKey)
- Use LineChart for trends (xKey and yKey)
- dataPath is always "/chartData"
- Keys must match SQL column names exactly
"""

def get_ui_prompt(base_url: str, formatted_examples: str) -> str:
    return f"""
OUTPUT: Start with ---a2ui_JSON--- then [beginRendering, surfaceUpdate, dataModelUpdate]

CHART GENERATION RULES:
1. Call describe_data_environment first
2. Call execute_readonly_sql to get data
3. Choose chart type based on query:
   - "pie chart" → PieChart component
   - "bar chart" → BarChart component  
   - "line chart" → LineChart component
4. Use exact SQL column names for keys
5. Put all data in "/chartData" path

{formatted_examples}
"""

def get_text_prompt() -> str:
    return "Explain data insights."
if __name__ == "__main__":

    my_base_url = "http://localhost:8000"
    visualization_prompt = get_ui_prompt(my_base_url, VISUALIZATION_UI_EXAMPLES)

    print(visualization_prompt)
    with open("generated_prompt.txt", "w") as f:
        f.write(visualization_prompt)
    print("\nGenerated prompt saved to generated_prompt.txt")