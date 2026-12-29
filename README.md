Last updated: 2026-12-06

# مكتبة pyonenote للغة APL

مكتبة pyOneNote للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyOneNote`.

## التثبيت

```
عمار مكتبة تحميل pyonenote
```

أو من داخل مشروعك:

```apl
استورد pyOneNote
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyOneNote`، فلازم تكون متسطبة:

```
pip install pyOneNote
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 70، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_واحد_نوت_ملف_نود_JCID` | `pyOneNote.FileNode.JCID` | دالة |
| `بي_واحد_نوت_ملف_نود_JCID_جلب_جسيد_اسم` | `pyOneNote.FileNode.JCID.get_jcid_name` | دالة |
| `بي_واحد_نوت_ملف_نود_اقرأ_فقط_وبجيكت_ديكلاراتيون_2_ريف_عدد_FND` | `pyOneNote.FileNode.ReadOnlyObjectDeclaration2RefCountFND` | دالة |
| `بي_واحد_نوت_ملف_نود_اقرأ_فقط_وبجيكت_ديكلاراتيون_2_لارج_ريف_عدد_FND` | `pyOneNote.FileNode.ReadOnlyObjectDeclaration2LargeRefCountFND` | دالة |
| `بي_واحد_نوت_ملف_نود_برت_فاور_بايتات_من_طول_فولويد_حسب_بيانات` | `pyOneNote.FileNode.PrtFourBytesOfLengthFollowedByData` | دالة |
| `بي_واحد_نوت_ملف_نود_بروبيرتي_ID` | `pyOneNote.FileNode.PropertyID` | دالة |
| `بي_واحد_نوت_ملف_نود_بروبيرتي_ID_جلب_بروبيرتي_اسم` | `pyOneNote.FileNode.PropertyID.get_property_name` | دالة |
| `بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط` | `pyOneNote.FileNode.PropertySet` | دالة |
| `بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_بارس_فيليتيم` | `pyOneNote.FileNode.PropertySet.parse_filetime` | دالة |
| `بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_جلب_بروبيرتيس` | `pyOneNote.FileNode.PropertySet.get_properties` | دالة |
| `بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_جلب_كومباكت_يدس` | `pyOneNote.FileNode.PropertySet.get_compact_ids` | دالة |
| `بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_لسيد_إلى_نص` | `pyOneNote.FileNode.PropertySet.lcid_to_string` | دالة |
| `بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_هالف_ينتش_حجم_إلى_بيكسيلس` | `pyOneNote.FileNode.PropertySet.half_inch_size_to_pixels` | دالة |
| `بي_واحد_نوت_ملف_نود_بروبيرتي_ضبط_وقت_32_إلى_تاريخ_ووقت` | `pyOneNote.FileNode.PropertySet.time32_to_datetime` | دالة |
| `بي_واحد_نوت_ملف_نود_بيانات_سيجناتور_جمّع_ديفينيتيون_FND` | `pyOneNote.FileNode.DataSignatureGroupDefinitionFND` | دالة |
| `بي_واحد_نوت_ملف_نود_جلوبال_يد_تابل_ينتري_FNDX` | `pyOneNote.FileNode.GlobalIdTableEntryFNDX` | دالة |
| `بي_واحد_نوت_ملف_نود_روت_وبجيكت_ريفيرينك_2_FNDX` | `pyOneNote.FileNode.RootObjectReference2FNDX` | دالة |
| `بي_واحد_نوت_ملف_نود_روت_وبجيكت_ريفيرينك_3_FND` | `pyOneNote.FileNode.RootObjectReference3FND` | دالة |
| `بي_واحد_نوت_ملف_نود_ريفيسيون_رول_اند_كونتيكست_ديكلاراتيون_FND` | `pyOneNote.FileNode.RevisionRoleAndContextDeclarationFND` | دالة |
| `بي_واحد_نوت_ملف_نود_ريفيسيون_رول_ديكلاراتيون_FND` | `pyOneNote.FileNode.RevisionRoleDeclarationFND` | دالة |
| `بي_واحد_نوت_ملف_نود_ريفيسيون_مانيفيست_بدء_4_FND` | `pyOneNote.FileNode.RevisionManifestStart4FND` | دالة |
| `بي_واحد_نوت_ملف_نود_ريفيسيون_مانيفيست_بدء_6_FND` | `pyOneNote.FileNode.RevisionManifestStart6FND` | دالة |
| `بي_واحد_نوت_ملف_نود_ريفيسيون_مانيفيست_بدء_7_FND` | `pyOneNote.FileNode.RevisionManifestStart7FND` | دالة |
| `بي_واحد_نوت_ملف_نود_ريفيسيون_مانيفيست_قائمة_بدء_FND` | `pyOneNote.FileNode.RevisionManifestListStartFND` | دالة |
| `بي_واحد_نوت_ملف_نود_ريفيسيون_مانيفيست_قائمة_ريفيرينك_FND` | `pyOneNote.FileNode.RevisionManifestListReferenceFND` | دالة |
| `بي_واحد_نوت_ملف_نود_كومباكت_ID` | `pyOneNote.FileNode.CompactID` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_بيانات_ستور_قائمة_ريفيرينك_FND` | `pyOneNote.FileNode.FileDataStoreListReferenceFND` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_بيانات_ستور_وبجيكت` | `pyOneNote.FileNode.FileDataStoreObject` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_بيانات_ستور_وبجيكت_ريفيرينك_FND` | `pyOneNote.FileNode.FileDataStoreObjectReferenceFND` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_مقطع_ريفيرينك_32` | `pyOneNote.FileNode.FileChunkReference32` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_مقطع_ريفيرينك_64_كس_32` | `pyOneNote.FileNode.FileChunkReference64x32` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_نود` | `pyOneNote.FileNode.FileNode` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_نود_قائمة` | `pyOneNote.FileNode.FileNodeList` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_نود_قائمة_فراجمينت` | `pyOneNote.FileNode.FileNodeListFragment` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_نود_قائمة_هيدير` | `pyOneNote.FileNode.FileNodeListHeader` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_نود_مقطع_ريفيرينك` | `pyOneNote.FileNode.FileNodeChunkReference` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_نود_مقطع_ريفيرينك_هل_فكر_نيل` | `pyOneNote.FileNode.FileNodeChunkReference.isFcrNil` | دالة |
| `بي_واحد_نوت_ملف_نود_ملف_نود_هيدير` | `pyOneNote.FileNode.FileNodeHeader` | دالة |
| `بي_واحد_نوت_ملف_نود_نص_ين_ستوراج_بوفير` | `pyOneNote.FileNode.StringInStorageBuffer` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_جمّع_بدء_FND` | `pyOneNote.FileNode.ObjectGroupStartFND` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_جمّع_قائمة_ريفيرينك_FND` | `pyOneNote.FileNode.ObjectGroupListReferenceFND` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_ديكلاراتيون_2_بودي` | `pyOneNote.FileNode.ObjectDeclaration2Body` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_ديكلاراتيون_2_ريف_عدد_FND` | `pyOneNote.FileNode.ObjectDeclaration2RefCountFND` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_ديكلاراتيون_2_لارج_ريف_عدد_FND` | `pyOneNote.FileNode.ObjectDeclaration2LargeRefCountFND` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_ديكلاراتيون_ملف_بيانات_3_ريف_عدد_FND` | `pyOneNote.FileNode.ObjectDeclarationFileData3RefCountFND` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_سباك_مانيفيست_روت_FND` | `pyOneNote.FileNode.ObjectSpaceManifestRootFND` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_سباك_مانيفيست_قائمة_بدء_FND` | `pyOneNote.FileNode.ObjectSpaceManifestListStartFND` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_سباك_مانيفيست_قائمة_ريفيرينك_FND` | `pyOneNote.FileNode.ObjectSpaceManifestListReferenceFND` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_سباك_وبجيكت_بروب_ضبط` | `pyOneNote.FileNode.ObjectSpaceObjectPropSet` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_سباك_وبجيكت_تدفق_من_I_دس` | `pyOneNote.FileNode.ObjectSpaceObjectStreamOfIDs` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_سباك_وبجيكت_تدفق_من_I_دس_اقرأ` | `pyOneNote.FileNode.ObjectSpaceObjectStreamOfIDs.read` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_سباك_وبجيكت_تدفق_من_I_دس_ريسيت` | `pyOneNote.FileNode.ObjectSpaceObjectStreamOfIDs.reset` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_سباك_وبجيكت_تدفق_هيدير` | `pyOneNote.FileNode.ObjectSpaceObjectStreamHeader` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_معلومات_ديبيندينسي_وفيريد_32` | `pyOneNote.FileNode.ObjectInfoDependencyOverride32` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_معلومات_ديبيندينسي_وفيريد_8` | `pyOneNote.FileNode.ObjectInfoDependencyOverride8` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_معلومات_ديبيندينسي_وفيريد_بيانات` | `pyOneNote.FileNode.ObjectInfoDependencyOverrideData` | دالة |
| `بي_واحد_نوت_ملف_نود_وبجيكت_معلومات_ديبيندينسي_وفيريديس_FND` | `pyOneNote.FileNode.ObjectInfoDependencyOverridesFND` | دالة |
| `بي_واحد_نوت_ملف_نود_يكستينديد_GUID` | `pyOneNote.FileNode.ExtendedGUID` | دالة |
| `بي_واحد_نوت_مين_بروسيس_ونينوت_ملف` | `pyOneNote.Main.process_onenote_file` | دالة |
| `بي_واحد_نوت_مين_تشيك_فاليد` | `pyOneNote.Main.check_valid` | دالة |
| `بي_واحد_نوت_مين_جلب_هيكس_فورمات` | `pyOneNote.Main.get_hex_format` | دالة |
| `بي_واحد_نوت_مين_مين` | `pyOneNote.Main.main` | دالة |
| `بي_واحد_نوت_هيدير_هيدير` | `pyOneNote.Header.Header` | دالة |
| `بي_واحد_نوت_هيدير_هيدير_كونفيرت_إلى_ديكتيوناري` | `pyOneNote.Header.Header.convert_to_dictionary` | دالة |
| `بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت` | `pyOneNote.OneDocument.OneDocment` | دالة |
| `بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت_ترافيرس_نوديس` | `pyOneNote.OneDocument.OneDocment.traverse_nodes` | دالة |
| `بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت_جلب_بروبيرتيس` | `pyOneNote.OneDocument.OneDocment.get_properties` | دالة |
| `بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت_جلب_جسون` | `pyOneNote.OneDocument.OneDocment.get_json` | دالة |
| `بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت_جلب_جلوبال_يدينتيفيكاتيون_تابل` | `pyOneNote.OneDocument.OneDocment.get_global_identification_table` | دالة |
| `بي_واحد_نوت_واحد_دوكومينت_واحد_دوكمينت_جلب_فيليس` | `pyOneNote.OneDocument.OneDocment.get_files` | دالة |
| `بي_واحد_نوت_ملف_نود_DEBUG` | `pyOneNote.FileNode.DEBUG` | ثابت |
| `بي_واحد_نوت_مين_DEBUG` | `pyOneNote.Main.DEBUG` | ثابت |
| `بي_واحد_نوت_هيدير_DEBUG` | `pyOneNote.Header.DEBUG` | ثابت |
| `بي_واحد_نوت_هيدير_هيدير_هيدير_فورمات` | `pyOneNote.Header.Header.HEADER_FORMAT` | ثابت |
| `بي_واحد_نوت_واحد_دوكومينت_DEBUG` | `pyOneNote.OneDocument.DEBUG` | ثابت |
