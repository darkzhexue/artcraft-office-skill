# 全量命令/工具索引（离线速查）

> 由本机 v0.20–v0.23 CLI 注册表自动导出，仅用于离线查找 id；**参数以本地 `commands/describe/tools` 为准**。

## WordCraft 0.21.0 — 685 条命令（按界面位置分组）

**Editing** (15)  
`text.insert`, `text.newParagraph`, `text.lineBreak`, `text.tab`, `text.backTab`, `text.insertTab`, `text.backspace`, `text.delete`, `text.deleteWordBack`, `text.deleteSentenceBack`, `text.deleteWordForward`, `text.toggleUnicode`, `text.typeCode`, `edit.spike`, `edit.insertSpike`

**Insert › Pages** (4)  
`text.pageBreak`, `insert.pageBreak`, `insert.blankPage`, `insert.coverPage`

**Layout › Breaks** (1)  
`text.columnBreak`

**Insert › Symbols** (10)  
`text.nbsp`, `text.nbHyphen`, `text.optionalHyphen`, `text.emDash`, `text.copyright`, `text.registered`, `text.trademark`, `text.ellipsis`, `insert.symbol`, `insert.equation`

**Navigation** (24)  
`caret.left`, `caret.right`, `caret.up`, `caret.down`, `caret.wordLeft`, `caret.wordRight`, `caret.home`, `caret.end`, `caret.paraUp`, `caret.paraDown`, `caret.docStart`, `caret.docEnd`, `caret.pageUp`, `caret.pageDown`, `caret.set`, `select.range`, `select.word`, `select.sentence`, `select.paragraph`, `select.dragUnit`, `select.line`, `select.text`, `select.collapse`, `edit.goBack`

**Home › Editing › Select** (4)  
`select.all`, `select.addObject`, `select.objects`, `select.similar`

**Editing › Selection** (2)  
`select.column`, `select.extend`

**Quick Access Toolbar** (6)  
`edit.undo`, `edit.undoTo`, `edit.undoHistory`, `edit.redo`, `edit.repeat`, `file.autosave`

**Home › Clipboard** (7)  
`edit.cut`, `edit.copy`, `edit.paste`, `edit.clipboardPane`, `edit.formatPainter`, `edit.copyFormat`, `edit.pasteFormat`

**Home › Clipboard › Paste** (4)  
`edit.pasteNestedTable`, `edit.pasteText`, `edit.pasteMerge`, `edit.pasteSpecial`

**Home › Clipboard › Clipboard Pane** (5)  
`edit.clipboardItems`, `edit.pasteClipboardItem`, `edit.pasteAllClipboard`, `edit.deleteClipboardItem`, `edit.clearClipboard`

**Home › Editing** (3)  
`edit.find`, `edit.replace`, `edit.findReplace`

**Home › Editing › Find** (4)  
`edit.advancedFind`, `edit.findNext`, `edit.findPrevious`, `edit.goto`

**Home › Editing › Replace** (1)  
`edit.replaceAll`

**Home › Font** (28)  
`format.bold`, `format.italic`, `format.underline`, `format.strikethrough`, `format.border`, `format.subscript`, `format.superscript`, `format.font`, `format.size`, `format.growFont`, `format.shrinkFont`, `format.growFont1`, `format.shrinkFont1`, `format.color`, `format.highlight`, `format.shading`, `format.changeCase`, `format.clear`, `format.resetChar`, `format.fontDialog`, `format.enclose`, `format.state`, `font.add`, `font.list`, `font.remove`, `font.loadSystem`, `format.phonetic`, `format.textEffects`

**Home › Font › Underline** (3)  
`format.doubleUnderline`, `format.wordUnderline`, `format.underlineColor`

**Home › Font › Font** (9)  
`format.doubleStrikethrough`, `format.allCaps`, `format.smallCaps`, `format.hidden`, `format.emboss`, `format.engrave`, `format.emphasisMark`, `format.set`, `format.setDefault`

**Home › Font › Text Effects** (2)  
`format.outline`, `format.shadow`

**Home › Font › Font › Advanced** (3)  
`format.spacing`, `format.scale`, `format.position`

**Home › Styles** (19)  
`format.charStyle`, `para.style`, `para.normal`, `para.heading1`, `para.heading2`, `para.heading3`, `styles.create`, `styles.modify`, `styles.updateToMatch`, `styles.delete`, `styles.manage`, `styles.setVisibility`, `styles.list`, `styles.pane`, `styles.apply`, `styles.addToGallery`, `styles.inspector`, `view.stylesPane`, `view.stylesPaneDock`

**Status Bar** (1)  
`font.missing`

**Home › Paragraph** (24)  
`para.alignLeft`, `para.alignCenter`, `para.alignRight`, `para.justify`, `para.distribute`, `para.align`, `para.rtl`, `para.ltr`, `para.indent`, `para.outdent`, `para.lineSpacing`, `para.reset`, `para.bullets`, `para.numbering`, `para.multilevel`, `para.moveUp`, `para.moveDown`, `para.promote`, `para.demote`, `para.shading`, `para.borders`, `para.sort`, `para.dialog`, `view.marks`

**Home › Paragraph › Paragraph** (6)  
`para.hangingIndent`, `para.removeHanging`, `para.tabs`, `para.outlineLevel`, `para.set`, `para.setDefault`

**Layout › Paragraph** (2)  
`para.indents`, `para.spacing`

**Home › Paragraph › Line Spacing** (5)  
`para.single`, `para.double`, `para.oneAndHalf`, `para.addSpaceBefore`, `para.removeSpaceAfter`

**Home › Paragraph › Bullets** (2)  
`para.listLevel`, `para.defineBullet`

**Home › Paragraph › Numbering** (3)  
`para.restartNumbering`, `para.setNumberingValue`, `para.defineNumber`

**Home › Paragraph › Line and Page Breaks** (4)  
`para.keepNext`, `para.keepLines`, `para.pageBreakBefore`, `para.widowControl`

**Home › Paragraph › Asian Typography** (1)  
`para.asianTypography`

**Home › Paragraph › Paragraph Tools** (9)  
`para.convertBreaks`, `para.blankBetween`, `para.separateParagraphs`, `para.removeBlank`, `para.trimLeadingSpaces`, `para.removeExtraSpaces`, `para.spacesToIndent`, `para.indentToSpaces`, `para.removeLineBreaks`

**Home › Paragraph › Multilevel List** (3)  
`list.define`, `list.get`, `list.multilevelPreset`

**Home › Styles › Style Inspector** (2)  
`styles.inspect`, `styles.inspectorClear`

**View › Views** (7)  
`view.printLayout`, `view.webLayout`, `view.draft`, `view.outline`, `view.readMode`, `view.markdownSource`, `view.markdownSourceText`

**Reading › Layout** (4)  
`view.readColumnWidth`, `view.readTextSize`, `view.readLineSpacing`, `view.readPageColor`

**View › Display** (2)  
`view.paperColor`, `view.textSmoothing`

**View › Show** (5)  
`view.hideWhiteSpace`, `view.ruler`, `view.gridlines`, `view.navigationPane`, `view.fieldCodes`

**View › Immersive** (3)  
`view.focus`, `view.fullScreenView`, `view.immersive`

**Table Layout › Table** (4)  
`table.viewGridlines`, `table.rtl`, `table.properties`, `table.moveDrag`

**View › Zoom** (7)  
`view.zoom`, `view.zoom100`, `view.zoomIn`, `view.zoomOut`, `view.onePage`, `view.multiplePages`, `view.pageWidth`

**View › Dark Mode** (2)  
`view.darkMode`, `view.interfaceTheme`

**Review › Comments** (9)  
`view.commentsPane`, `review.newComment`, `review.reply`, `review.editComment`, `review.deleteComment`, `review.resolveComment`, `review.nextComment`, `review.previousComment`, `review.comments`

**Review › Accessibility** (3)  
`view.accessibilityPane`, `view.altTextPane`, `file.accessibility`

**Shape Format › Shape Styles** (4)  
`view.formatShapePane`, `shape.outline`, `shape.effects`, `shape.fill`

**View › Window** (7)  
`view.newWindow`, `view.switchWindows`, `view.split`, `view.arrangeAll`, `view.sideBySide`, `view.syncScroll`, `view.fullScreen`

**View** (1)  
`view.state`

**File › Options › Advanced** (3)  
`view.numeral`, `text.overtype`, `defaults.reset`

**Outlining › Outline Tools** (24)  
`outline.promoteToHeading1`, `outline.promote`, `outline.demote`, `outline.demoteToBody`, `outline.level`, `outline.moveUp`, `outline.moveDown`, `outline.expand`, `outline.collapse`, `outline.toggle`, `outline.selectSubtree`, `outline.showLevel`, `outline.showLevel1`, `outline.showLevel2`, `outline.showLevel3`, `outline.showLevel4`, `outline.showLevel5`, `outline.showLevel6`, `outline.showLevel7`, `outline.showLevel8`, `outline.showLevel9`, `outline.showAll`, `outline.firstLineOnly`, `outline.showFormatting`

**Outlining › Close** (1)  
`outline.close`

**Outlining** (1)  
`outline.state`

**Insert › Tables** (5)  
`insert.table`, `table.fromText`, `table.quick`, `table.draw`, `insert.spreadsheet`

**Insert › Illustrations** (6)  
`insert.picture`, `insert.icon`, `insert.shape`, `insert.smartArt`, `insert.chart`, `insert.canvas`

**Insert › Text** (7)  
`insert.textBox`, `insert.dateTime`, `insert.dropCap`, `insert.wordArt`, `insert.quickParts`, `insert.signatureLine`, `insert.object`

**Insert › Links** (6)  
`insert.link`, `link.targets`, `insert.removeLink`, `insert.bookmark`, `insert.deleteBookmark`, `insert.crossReference`

**Insert › Header & Footer** (5)  
`insert.header`, `insert.footer`, `insert.pageNumber`, `insert.createHeader`, `insert.createFooter`

**Insert › Header & Footer › Header** (2)  
`insert.editHeader`, `insert.removeHeader`

**Insert › Header & Footer › Footer** (2)  
`insert.editFooter`, `insert.removeFooter`

**Header & Footer** (2)  
`insert.closeHeader`, `insert.removeEmptyHeaders`

**Insert › Text › Quick Parts** (14)  
`insert.field`, `insert.dateField`, `insert.timeField`, `insert.pageField`, `fields.toggleCode`, `fields.setCode`, `fields.unlink`, `fields.lock`, `fields.unlock`, `fields.next`, `fields.previous`, `fields.selected`, `insert.autoText`, `insert.docProperty`

**Home › Paragraph › Borders** (1)  
`insert.horizontalLine`

**Insert › Text › Object** (1)  
`insert.textFromFile`

**Equation** (15)  
`equation.edit`, `equation.exit`, `equation.type`, `equation.move`, `equation.backspace`, `equation.delete`, `equation.deleteSurrounding`, `equation.enter`, `equation.display`, `equation.justify`, `equation.number`, `equation.set`, `equation.get`, `equation.structureActions`, `equation.structure`

**Equation › Structures** (2)  
`equation.insertStructure`, `equation.gallery`

**Equation › Symbols** (1)  
`equation.insertSymbol`

**Equation › Conversions** (2)  
`equation.convert`, `equation.inputFormat`

**Equation › Tools** (1)  
`equation.normalText`

**Layout › Page Setup** (13)  
`layout.margins`, `layout.orientation`, `layout.size`, `layout.columns`, `layout.break`, `layout.lineNumbers`, `layout.hyphenation`, `layout.fitOnePage`, `layout.pageSetup`, `layout.sectionRtl`, `layout.textDirection`, `layout.section`, `layout.setDefault`

**Layout › Page Setup › Hyphenation** (1)  
`layout.manualHyphenation`

**Layout › Page Setup › Layout** (1)  
`layout.verticalAlign`

**Header & Footer › Options** (2)  
`layout.differentFirstPage`, `layout.differentOddEven`

**Insert › Header & Footer › Page Number** (1)  
`layout.pageNumberFormat`

**Layout › Page Setup › Document Grid** (1)  
`layout.documentGrid`

**Table Layout › Rows & Columns** (5)  
`table.insertRowAbove`, `table.insertRowBelow`, `table.insertColumnLeft`, `table.insertColumnRight`, `table.insertAt`

**Table Layout › Rows & Columns › Delete** (4)  
`table.deleteRow`, `table.deleteColumn`, `table.deleteTable`, `table.deleteCells`

**Table Layout › Merge** (3)  
`table.merge`, `table.split`, `table.splitTable`

**Table Design › Table Styles** (5)  
`table.style`, `table.shading`, `table.newStyle`, `table.modifyStyle`, `table.deleteStyle`

**Table Design › Table Style Options** (1)  
`table.look`

**Table Design › Borders** (2)  
`table.borders`, `table.borderPainter`

**Table Layout › Alignment** (3)  
`table.cellAlign`, `table.textDirection`, `table.cellMargins`

**Table Layout › Cell Size** (7)  
`table.autofit`, `table.distributeColumns`, `table.distributeRows`, `table.columnWidth`, `table.rowHeight`, `table.resizeDrag`, `table.fitColumn`

**Table Layout › Data** (4)  
`table.repeatHeader`, `table.sort`, `table.toText`, `table.formula`

**Table Layout › Table › Properties** (1)  
`table.altText`

**Table Layout › Table › Select** (5)  
`table.selectTable`, `table.selectRow`, `table.selectColumn`, `table.selectCell`, `table.selectAt`

**Table Layout › Draw** (1)  
`table.eraser`

**Review › Tracking** (5)  
`review.trackChanges`, `review.markup`, `review.trackingOptions`, `review.changes`, `review.showMarkup`

**Review › Changes** (8)  
`review.acceptAll`, `review.rejectAll`, `review.accept`, `review.reject`, `review.acceptAndNext`, `review.rejectAndNext`, `review.nextChange`, `review.previousChange`

**Review › Proofing** (8)  
`review.wordCount`, `review.spelling`, `review.issues`, `review.suggestions`, `review.addToDictionary`, `review.ignoreAll`, `review.applySuggestion`, `review.thesaurus`

**File › Options › Proofing** (2)  
`review.proofing`, `tools.autocorrect`

**File › Info** (7)  
`file.rename`, `file.properties`, `file.inspect`, `file.protect`, `file.versions`, `file.recover`, `file.compatibility`

**File** (9)  
`file.new`, `file.open`, `file.save`, `file.saveAs`, `file.print`, `file.close`, `file.info`, `file.options`, `file.share`

**File › Info › Protect Document** (1)  
`file.encrypt`

**File › Export** (3)  
`file.exportPdf`, `file.exportPng`, `file.strictReport`

**File › Print** (2)  
`file.printMarkup`, `file.printPdf`

**Agents** (7)  
`file.closeDocument`, `document.inspect`, `document.text`, `document.paragraph`, `document.selection`, `document.layout`, `document.setText`

**File › Options › General** (1)  
`file.setAuthor`

**File › Options › Save** (2)  
`file.privacyOptions`, `file.privacy`

**File › Options › Language** (4)  
`proof.packs`, `proof.installPack`, `proof.removePack`, `review.language.preferred`

**Design › Document Formatting** (9)  
`design.theme`, `design.themeFonts`, `design.themeColors`, `design.styleSet`, `design.paragraphSpacing`, `design.scaleFontSizes`, `design.setDefault`, `design.themes`, `design.effects`

**Design › Page Background** (3)  
`design.watermark`, `design.pageColor`, `design.pageBorders`

**Home › Styles › Modify Style** (1)  
`styles.setDefault`

**References › Table of Contents** (4)  
`references.toc`, `references.updateToc`, `references.removeToc`, `references.addText`

**References › Footnotes** (6)  
`references.footnote`, `references.endnote`, `references.convertNotes`, `references.nextFootnote`, `references.notes`, `references.noteOptions`

**References › Captions** (3)  
`references.caption`, `references.tableOfFigures`, `references.updateFigures`

**References** (1)  
`references.updateFields`

**Mailings › Start Mail Merge** (3)  
`mailings.start`, `mailings.recipients`, `mailings.editRecipients`

**Mailings › Start Mail Merge › Edit Recipient List** (2)  
`mailings.filterRecipients`, `mailings.sortRecipients`

**Mailings › Write & Insert Fields** (6)  
`mailings.insertField`, `mailings.addressBlock`, `mailings.greetingLine`, `mailings.rules`, `mailings.matchFields`, `mailings.highlightFields`

**Mailings › Preview Results** (7)  
`mailings.preview`, `mailings.next`, `mailings.previous`, `mailings.first`, `mailings.last`, `mailings.goToRecord`, `mailings.findRecipient`

**Mailings › Finish** (2)  
`mailings.checkErrors`, `mailings.finish`

**Mailings › Finish › Finish & Merge** (1)  
`mailings.printDocuments`

**Mailings › Create** (2)  
`mailings.envelopes`, `mailings.labels`

**References › Citations & Bibliography** (4)  
`references.sources`, `references.citation`, `references.citationStyle`, `references.bibliography`

**References › Table of Authorities** (3)  
`references.markCitation`, `references.tableOfAuthorities`, `references.updateAuthorities`

**References › Research** (1)  
`references.researcher`

**References › Index** (3)  
`references.markEntry`, `references.index`, `references.updateIndex`

**Picture Format › Size** (2)  
`picture.size`, `picture.crop`

**Picture Format › Accessibility** (1)  
`picture.altText`

**Shape Format › Accessibility** (1)  
`object.altText`

**Picture Format › Adjust** (9)  
`picture.corrections`, `picture.color`, `picture.iconColor`, `picture.effects`, `picture.transparency`, `picture.removeBackground`, `picture.compress`, `picture.reset`, `picture.change`

**Picture Format › Picture Styles** (2)  
`picture.style`, `picture.border`

**Layout › Arrange** (14)  
`arrange.rotate`, `arrange.rotation`, `arrange.wrap`, `arrange.wrapText`, `arrange.position`, `arrange.bringForward`, `arrange.sendBackward`, `arrange.align`, `arrange.selectionPane`, `arrange.bounds`, `arrange.copyTo`, `arrange.nudge`, `arrange.group`, `arrange.ungroup`

**Layout › Arrange › Wrap Text** (1)  
`arrange.moveWithText`

**Shape Format › Size** (1)  
`shape.size`

**Shape Format › Arrange** (1)  
`shape.rotation`

**Shape Format › Insert Shapes** (2)  
`shape.change`, `shape.connect`

**Shape Format › Text** (4)  
`shape.textDirection`, `shape.alignText`, `shape.link`, `shape.breakLink`

**SmartArt Design › Create Graphic** (5)  
`smartArt.items`, `smartArt.textPane`, `smartArt.addShape`, `smartArt.promote`, `smartArt.demote`

**SmartArt Design › Layouts** (1)  
`smartArt.layout`

**SmartArt Design › Diagram Styles** (2)  
`smartArt.colors`, `smartArt.itemColor`

**SmartArt Design › Reset** (1)  
`smartArt.reset`

**Chart Design › Type** (1)  
`chart.type`

**Chart Design › Data** (1)  
`chart.editData`

**Chart Design › Chart Layouts › Add Chart Element** (3)  
`chart.title`, `chart.legend`, `chart.dataLabels`

**Draw › Tools** (7)  
`draw.select`, `draw.lasso`, `draw.lassoMove`, `draw.lassoDelete`, `draw.lassoColor`, `draw.eraser`, `draw.erase`

**Draw › Pens** (6)  
`draw.pen`, `draw.pencil`, `draw.highlighter`, `draw.addPen`, `draw.removePen`, `draw.stroke`

**Draw › Convert** (2)  
`draw.inkToShape`, `draw.convertInk`

**Draw › Replay** (1)  
`draw.replay`

**Review › Ink** (1)  
`review.hideInk`

**Shape Format › Drawing Canvas** (5)  
`canvas.fit`, `canvas.expand`, `canvas.scale`, `select.member`, `canvas.member`

**Shape Format › Decorative Text Styles** (4)  
`wordArt.style`, `wordArt.textFill`, `wordArt.textOutline`, `wordArt.transform`

**View › Macros** (2)  
`tools.recordMacro`, `tools.macros`

**File › Options** (2)  
`tools.customizeKeyboard`, `tools.customizeRibbon`

**Title Bar** (1)  
`tools.search`

**Review › Compare** (2)  
`review.compare`, `review.combine`

**File › New** (2)  
`file.newFromTemplate`, `file.listTemplates`

**File › Save As** (1)  
`file.saveTemplate`

**Header & Footer › Navigation** (3)  
`layout.linkToPrevious`, `hf.next`, `hf.previous`

**Header & Footer › Position** (1)  
`hf.position`

**Review › Language** (1)  
`review.language`

**Home › Editor** (1)  
`review.editor`

**View › Page Movement** (2)  
`view.vertical`, `view.sideToSide`

**View › Templates** (1)  
`tools.templates`

**View › Templates › Templates and Add-ins** (4)  
`tools.attachTemplate`, `tools.detachTemplate`, `tools.linkStyles`, `tools.updateStyles`

**View › Templates › Organizer** (3)  
`styles.organizer`, `styles.copyFrom`, `styles.rename`

**Review › Protect** (1)  
`review.restrict`

**Review › Speech** (8)  
`review.readAloud`, `readAloud.playPause`, `readAloud.next`, `readAloud.previous`, `readAloud.stop`, `readAloud.speed`, `readAloud.skipCitations`, `readAloud.status`

**Citations › Citations** (1)  
`caret.pastCitation`

**Developer › Controls** (16)  
`developer.richText`, `developer.plainText`, `developer.picture`, `developer.buildingBlock`, `developer.checkBox`, `developer.comboBox`, `developer.dropDown`, `developer.datePicker`, `developer.repeatingSection`, `developer.designMode`, `developer.properties`, `developer.control`, `developer.toggleCheckBox`, `developer.chooseItem`, `developer.setDate`, `developer.removeControl`

## DeckCraft 0.20.0 — 331 条命令（按前缀分组）

**file.** (19)  
`new`, `templates`, `open`, `adopt`, `openBytes`, `save`, `saveAs`, `saveTemplate`, `saveBytes`, `export`, `info`, `render`, `close`, `properties`, `recovery.save`, `recovery.list`, `recovery.open`, `recovery.discard`, `revert`

**slide.** (22)  
`colorAt`, `new`, `duplicate`, `delete`, `move`, `go`, `next`, `previous`, `first`, `last`, `selectRange`, `selectSlides`, `hide`, `layout`, `reset`, `notes`, `rename`, `fromOutline`, `reuseList`, `reuse`, `inspect`, `actions`

**window.** (1)  
`next`

**edit.** (12)  
`undo`, `redo`, `cut`, `copy`, `paste`, `pasteSpecial`, `pasteText`, `duplicate`, `delete`, `selectAll`, `deselect`, `select`

**section.** (5)  
`add`, `rename`, `remove`, `removeAll`, `move`

**shape.** (37)  
`insert`, `presets`, `action`, `connect`, `freeform`, `sites`, `move`, `resize`, `setBounds`, `rotate`, `sizePosition`, `flip`, `adjust`, `change`, `smoothCorners`, `fill`, `line`, `effects`, `quickStyle`, `rename`, `altText`, `visible`, `lock`, `setDefault`, `merge`, `editPoints`, `points`, `movePoint`, `addPoint`, `pointType`, `moveHandle`, `deletePoint`, `deleteSegment`, `segmentType`, `openPath`, `closePath`, `inspect`

**insert.** (18)  
`icon`, `icons`, `textBox`, `picture`, `photoAlbum`, `photoAlbumEdit`, `table`, `chart`, `audio`, `video`, `wordArt`, `slideNumber`, `dateTime`, `symbol`, `hyperlink`, `smartArt`, `actionButton`, `zoom`

**chart.** (3)  
`type`, `data`, `options`

**smartArt.** (13)  
`nodes`, `setNodes`, `addNode`, `removeNode`, `promote`, `demote`, `layout`, `fromText`, `toText`, `toShapes`, `picture`, `style`, `colors`

**draw.** (1)  
`inkToShape`

**picture.** (12)  
`crop`, `adjust`, `reset`, `change`, `removeBackground`, `style`, `styles`, `recolor`, `recolors`, `transparentColor`, `artisticEffect`, `compress`

**media.** (9)  
`options`, `play`, `pause`, `toggle`, `stop`, `seek`, `info`, `posterFrame`, `gifPlay`

**guide.** (4)  
`add`, `move`, `delete`, `list`

**arrange.** (15)  
`bringToFront`, `bringForward`, `sendBackward`, `sendToBack`, `reorder`, `group`, `ungroup`, `regroup`, `align`, `distribute`, `rotateLeft`, `rotateRight`, `flipHorizontal`, `flipVertical`, `nudge`

**selection.** (3)  
`select`, `showAll`, `hideAll`

**font.** (4)  
`used`, `replace`, `add`, `rescan`

**text.** (17)  
`edit`, `exit`, `autocorrect`, `insert`, `compose`, `commit`, `delete`, `deleteSurrounding`, `move`, `select`, `selectAll`, `selectWord`, `selectParagraph`, `set`, `get`, `find`, `replace`

**format.** (47)  
`bold`, `italic`, `underline`, `strikethrough`, `superscript`, `subscript`, `font`, `size`, `grow`, `shrink`, `color`, `textTransparency`, `language`, `languageAll`, `highlight`, `case`, `caps`, `spacing`, `clear`, `fontDialog`, `textShadow`, `textOutline`, `textWarp`, `align`, `rtl`, `alignLeft`, `alignCenter`, `alignRight`, `justify`, `bullets`, `numbering`, `indent`, `outdent`, `lineSpacing`, `paragraph`, `ruler`, `paragraphDialog`, `tabs`, `anchor`, `direction`, `columns`, `autofit`, `wrap`, `margins`, `painter`, `painterApply`, `state`

**design.** (14)  
`theme`, `browseTheme`, `themes`, `colors`, `variant`, `variants`, `fonts`, `effects`, `background`, `hideBackgroundGraphics`, `slideSize`, `headerFooter`, `ideas`, `applyIdea`

**view.** (4)  
`slideMaster`, `handoutMaster`, `notesMaster`, `closeMaster`

**handout.** (1)  
`placeholders`

**notes.** (1)  
`placeholders`

**master.** (6)  
`insertLayout`, `renameLayout`, `deleteLayout`, `insertPlaceholder`, `preserve`, `placeholders`

**transition.** (6)  
`set`, `options`, `timing`, `sound`, `applyAll`, `list`

**animation.** (11)  
`set`, `add`, `remove`, `move`, `timing`, `options`, `clear`, `painter`, `painterApply`, `list`, `get`

**table.** (21)  
`insertRowAbove`, `insertRowBelow`, `insertColumnLeft`, `insertColumnRight`, `deleteRow`, `deleteColumn`, `merge`, `split`, `style`, `options`, `cellFill`, `borders`, `cellMargins`, `cellAlign`, `distributeRows`, `distributeColumns`, `columnWidth`, `rowHeight`, `drawLine`, `eraseLine`, `selectCells`

**comment.** (7)  
`add`, `reply`, `delete`, `resolve`, `list`, `next`, `prev`

**review.** (12)  
`accessibility`, `spelling`, `spellingChange`, `addToDictionary`, `dictionary`, `thesaurus`, `replaceWord`, `compare`, `revisions`, `accept`, `reject`, `endCompare`

**show.** (4)  
`fromStart`, `fromCurrent`, `setup`, `customShow`

**document.** (1)  
`inspect`

**commands.** (1)  
`list`

## GridCraft 0.20.0 — 391 条命令（按前缀分组）

**file.** (13)  
`new`, `open`, `save`, `saveAs`, `saveBytes`, `close`, `exportCsv`, `exportHtml`, `properties`, `options`, `exportPdf`, `print`, `printPreview`

**window.** (3)  
`activate`, `close`, `list`

**cell.** (3)  
`set`, `get`, `toggleCheckbox`

**range.** (3)  
`setValues`, `fill`, `move`

**selection.** (8)  
`set`, `move`, `next`, `nextCorner`, `currentRegion`, `row`, `column`, `stats`

**edit.** (26)  
`selectAll`, `goTo`, `goToSpecial`, `undo`, `redo`, `copy`, `cut`, `paste`, `pasteSpecial`, `clearClipboard`, `clearAll`, `clearFormats`, `clearContents`, `clearComments`, `clearHyperlinks`, `fillDown`, `fillRight`, `fillUp`, `fillLeft`, `autoFill`, `fillSeries`, `flashFill`, `find`, `replace`, `formatPainter`, `beginEdit`

**home.** (64)  
`bold`, `italic`, `underline`, `doubleUnderline`, `strikethrough`, `superscript`, `subscript`, `fontName`, `fontSize`, `increaseFontSize`, `decreaseFontSize`, `fontColor`, `fillColor`, `borders`, `formatCells`, `alignLeft`, `alignCenter`, `alignRight`, `justify`, `alignTop`, `alignMiddle`, `alignBottom`, `wrapText`, `shrinkToFit`, `increaseIndent`, `decreaseIndent`, `orientation`, `mergeCenter`, `mergeAcross`, `mergeCells`, `unmergeCells`, `numberFormat`, `accounting`, `percent`, `comma`, `increaseDecimal`, `decreaseDecimal`, `cellStyle`, `rowHeight`, `columnWidth`, `autofitRowHeight`, `autofitColumnWidth`, `defaultWidth`, `hideRows`, `hideColumns`, `unhideRows`, `unhideColumns`, `lockCell`, `insertRows`, `insertColumns`, `deleteRows`, `deleteColumns`, `insertCells`, `insertCopiedCells`, `deleteCells`, `insertSheet`, `deleteSheet`, `formatAsTable`, `conditionalFormat`, `clearRules`, `manageRules`, `drawBorder`, `newCellStyle`, `addIns`

**sheet.** (10)  
`moveColumns`, `rename`, `move`, `tabColor`, `hide`, `unhide`, `activate`, `next`, `previous`, `read`

**insert.** (21)  
`table`, `chart`, `recommendedCharts`, `chartRecommendations`, `sparkline`, `picture`, `shape`, `icons`, `textBox`, `link`, `symbol`, `button`, `slider`, `spinButton`, `equation`, `checkbox`, `wordArt`, `pivotTable`, `recommendedPivotTables`, `pivotChart`, `slicer`

**table.** (14)  
`totalRow`, `bandedRows`, `bandedColumns`, `headerRow`, `firstColumn`, `lastColumn`, `style`, `rename`, `convertToRange`, `totalFunction`, `resize`, `removeDuplicates`, `summarizePivot`, `insertSlicer`

**chart.** (13)  
`set`, `switchRowColumn`, `delete`, `addElement`, `quickLayout`, `changeColors`, `selectData`, `setValuesRange`, `changeType`, `move`, `formatSelection`, `shapeFill`, `shapeOutline`

**shape.** (1)  
`setText`

**object.** (3)  
`delete`, `move`, `setAnchorMode`

**link.** (1)  
`open`

**review.** (21)  
`newNote`, `newComment`, `replyComment`, `resolveComment`, `deleteComment`, `showNote`, `protectSheet`, `unprotectSheet`, `protectWorkbook`, `workbookStatistics`, `allowEditRanges`, `checkAccessibility`, `previousComment`, `nextComment`, `showComments`, `showAllNotes`, `convertToComments`, `spelling`, `addToDictionary`, `changeSpelling`, `thesaurus`

**control.** (5)  
`format`, `assign`, `setValue`, `press`, `list`

**equation.** (1)  
`edit`

**data.** (42)  
`sortAscending`, `sortDescending`, `sort`, `filter`, `filterBy`, `clearFilter`, `reapply`, `removeDuplicates`, `textToColumns`, `validation`, `validate`, `validationList`, `circleInvalid`, `group`, `ungroup`, `hideDetail`, `showDetail`, `showLevels`, `outlineSettings`, `subtotal`, `flashFill`, `fromTextCsv`, `getData`, `fromTableRange`, `queriesConnections`, `solver`, `solverReport`, `solverSaveModel`, `solverLoadModel`, `solverReset`, `refreshAll`, `goalSeek`, `scenarioManager`, `scenarioAdd`, `scenarioShow`, `scenarioDelete`, `scenarioSummary`, `dataTable`, `advancedFilter`, `consolidate`, `forecastSheet`, `analysisToolPak`

**formulas.** (32)  
`autoSum`, `insertFunction`, `functions`, `defineName`, `deleteName`, `nameManager`, `createFromSelection`, `pasteName`, `tracePrecedents`, `traceDependents`, `traceError`, `selectPrecedents`, `selectDependents`, `removeArrows`, `showFormulas`, `convertToNumber`, `errorChecking`, `evaluateFormula`, `evaluate`, `calculateNow`, `calculateSheet`, `calculationOptions`, `recentlyUsed`, `financial`, `logical`, `text`, `dateTime`, `lookupReference`, `mathTrig`, `moreFunctions`, `useInFormula`, `watchWindow`

**view.** (30)  
`freezePanes`, `freezeTopRow`, `freezeFirstColumn`, `unfreezePanes`, `gridlines`, `headings`, `showZeros`, `showOutlineSymbols`, `showObjects`, `showSheetTabs`, `showHorizontalScrollBar`, `showVerticalScrollBar`, `rightToLeft`, `zoom`, `zoom100`, `formulaBar`, `statusBar`, `zoomToSelection`, `normal`, `pageLayout`, `pageBreakPreview`, `customViews`, `split`, `newWindow`, `arrangeAll`, `hideWindow`, `unhideWindow`, `switchWindows`, `ruler`, `macros`

**pageLayout.** (16)  
`orientation`, `size`, `margins`, `printArea`, `printTitles`, `scaleToFit`, `printGridlines`, `printHeadings`, `breaks`, `headerFooter`, `theme`, `themeColors`, `themeFonts`, `themeEffects`, `background`, `pageSetup`

**document.** (1)  
`inspect`

**history.** (1)  
`list`

**app.** (1)  
`commands`

**arrange.** (6)  
`bringForward`, `sendBackward`, `selectionPane`, `align`, `group`, `rotate`

**automate.** (7)  
`recordActions`, `newScript`, `allScripts`, `runScript`, `trustScripts`, `deleteScript`, `stopAction`

**macro.** (9)  
`list`, `get`, `save`, `delete`, `rename`, `run`, `check`, `record`, `debug`

**draw.** (5)  
`pen`, `eraser`, `lasso`, `stroke`, `inkToShape`

**wordArt.** (1)  
`set`

**pivot.** (22)  
`calculatedField`, `fields`, `fieldList`, `list`, `addField`, `removeField`, `moveField`, `valueSettings`, `filter`, `sort`, `group`, `collapse`, `layout`, `grandTotals`, `subtotals`, `reportLayout`, `style`, `refresh`, `changeSource`, `showDetails`, `options`, `delete`

**python.** (2)  
`set`, `output`

**slicer.** (4)  
`toggle`, `selectAll`, `clear`, `delete`

**analysis.** (2)  
`addTotal`, `addSparklines`

## PdfCraft 0.23.2 — 217 个自动化工具（JSON Schema 见 `pdfcraft-cli tools`）

`doc_bates_multi`, `doc_batch`, `doc_fix_hairlines`, `attachment_add`, `attachment_delete`, `doc_convert_colours`, `attachment_edit`, `doc_open`, `doc_list`, `doc_info`, `doc_close`, `doc_save`, `doc_rename`, `doc_set_info`, `page_render`, `model_render`, `object_list`, `object_move`, `object_copy`, `object_paste`, `text_word_count`, `text_extract`, `text_find`, `text_replace`, `page_rotate`, `page_enhance_camera`, `page_enhance_scan`, `page_delete`, `page_move`, `page_reverse`, `page_insert_blank`, `page_insert_file`, `page_extract`, `doc_combine`, `doc_create_multiple`, `doc_split`, `bookmark_list`, `bookmark_add`, `bookmark_export`, `bookmark_import`, `bookmark_copy`, `bookmark_rename`, `bookmark_delete`, `bookmark_move`, `bookmark_set_page`, `bookmark_set_style`, `bookmark_from_structure`, `bookmark_suggest`, `text_styles`, `bookmark_from_text_styles`, `page_number`, `form_fields`, `form_fill`, `form_focus`, `form_reset`, `form_add_field`, `form_add_field_table`, `stamp_custom`, `model_add`, `form_set_image`, `form_set_props`, `form_tab_order`, `form_calculation_order`, `doc_export_data`, `doc_import_data`, `form_delete_field`, `redact_mark`, `redact_apply`, `redact_clear`, `doc_hidden_info`, `doc_remove_hidden`, `doc_audit_redactions`, `printers`, `print_color_profiles`, `printer_options`, `printer_papers`, `doc_print`, `content_list`, `page_add_text`, `page_add_image`, `content_update`, `content_copy`, `content_delete`, `link_list`, `link_open`, `link_add`, `link_edit`, `link_run_javascript`, `link_delete`, `links_from_urls`, `links_remove`, `measure_distance`, `measure_perimeter`, `measure_area`, `measure_info`, `measure_list`, `measure_scale`, `measure_snap`, `measure_export`, `comment_list`, `comment_add`, `comment_reply`, `comment_set_status`, `sign_list`, `sign_id_create`, `sign_windows_ids`, `sign_keychain_ids`, `sign_document`, `sign_trust`, `comment_mark`, `comment_lock`, `layer_set`, `comments_hide`, `view_reading_colors`, `comments_summarize`, `comment_edit`, `comment_image_preview`, `comment_delete`, `comment_popup`, `comments_copy`, `comments_paste`, `doc_protect`, `doc_unprotect`, `page_replace`, `page_duplicate`, `page_templates`, `page_template_spawn`, `page_template_set_hidden`, `page_transition_set`, `page_set_box`, `doc_header_footer`, `doc_watermark`, `doc_background`, `doc_printer_marks`, `doc_backdrops`, `doc_remove_marks`, `doc_export_images`, `accessibility_autotag_preview`, `accessibility_autotag_apply`, `accessibility_autotag_form_fields`, `accessibility_check`, `accessibility_find_untagged`, `accessibility_report`, `accessibility_review_record`, `accessibility_review_save`, `accessibility_review_load`, `accessibility_review_html`, `accessibility_fix`, `accessibility_figures`, `accessibility_set_alt`, `accessibility_tags`, `accessibility_tag_content`, `accessibility_set_tag_property`, `accessibility_mark_tag_artifact`, `accessibility_layout_table_to_blocks`, `accessibility_move_tag`, `form_merge_data`, `js_run`, `js_event`, `js_page`, `js_advance`, `js_document_scripts`, `js_set_document_script`, `form_set_script`, `doc_export_office`, `pdfa_verify`, `print_readiness`, `pdfa_convert`, `standards_remove_id`, `action_list`, `action_run`, `doc_compare`, `doc_compare_report`, `doc_compare_mark`, `form_detect_fields`, `form_actions`, `form_set_actions`, `js_enabled`, `ocr_recognize`, `ocr_words`, `ocr_review_apply`, `ocr_dictionary`, `ocr_recognize_files`, `ocr_status`, `doc_export_all_images`, `doc_export_text`, `fill_sign_add`, `fill_sign_date_format`, `doc_create`, `doc_reduce`, `doc_initial_view`, `doc_audit_space`, `text_lines`, `image_hit`, `page_images`, `image_edit`, `image_save`, `text_font_files`, `text_font_import`, `text_fonts`, `text_prepare`, `text_paragraphs`, `text_edit_layout`, `text_edit`, `text_script`, `doc_revisions`, `doc_open_revision`, `doc_optimize`, `doc_flatten`, `xfa_to_static`, `edit_undo`, `edit_redo`, `command_list`, `command_run`, `command_batch`, `doc_inspect`, `render_preview`
