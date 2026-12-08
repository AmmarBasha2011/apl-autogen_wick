"""مولّد تلقائياً — مكتبة autogen_wick لـ APL.

مكتبة autogen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية autogen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTOGEN_WICK_FUNCS = {
    "اوتوجين_بكج_باريتي_باريتي": "autogen.pkg.parity.parity",
    "اوتوجين_بكج_باريتي_بيرموتاتيون_باريتي": "autogen.pkg.parity.permutation_parity",
    "اوتوجين_بكج_ريتورنوب_ريتورنوب": "autogen.pkg.returnop.returnop",
    "اوتوجين_بكج_ريتورنوب_ريتورنوب_2": "autogen.pkg.returnop.returnop2",
    "اوتوجين_بكج_فونك_يوت_اديتيون_ماتريكس": "autogen.pkg.func_ewt.addition_matrix",
    "اوتوجين_بكج_فونك_يوت_ارانج": "autogen.pkg.func_ewt.arrange",
    "اوتوجين_بكج_فونك_يوت_اكتب_نورمال_وردير": "autogen.pkg.func_ewt.write_normal_order",
    "اوتوجين_بكج_فونك_يوت_تشيك_فور_سام_كونتراكتيون": "autogen.pkg.func_ewt.check_for_same_contraction",
    "اوتوجين_بكج_فونك_يوت_سوب_1D": "autogen.pkg.func_ewt.sub_1D",
    "اوتوجين_بكج_فونك_يوت_قائمة_من_يكسكب": "autogen.pkg.func_ewt.list_of_excp",
    "اوتوجين_بكج_فونك_يوت_كومولانت": "autogen.pkg.func_ewt.cummulant",
    "اوتوجين_بكج_فونك_يوت_كونتراكتيدوبج": "autogen.pkg.func_ewt.contractedobj",
    "اوتوجين_بكج_فونك_يوت_كونتراكتيدوبج_قيمة": "autogen.pkg.func_ewt.contractedobj.value",
    "اوتوجين_بكج_فونك_يوت_لوب_بريسينت": "autogen.pkg.func_ewt.loop_present",
    "اوتوجين_بكج_فونك_يوت_لوب_بريسينت_1": "autogen.pkg.func_ewt.loop_present1",
    "اوتوجين_بكج_فونك_يوت_ماتريكس_كون": "autogen.pkg.func_ewt.matrix_con",
    "اوتوجين_بكج_فونك_يوت_ماتريكس_كون_ماك_فور": "autogen.pkg.func_ewt.matrix_con.make_for",
    "اوتوجين_بكج_فونك_يوت_ماك_وبيراتورس": "autogen.pkg.func_ewt.make_operators",
    "اوتوجين_بكج_فونك_يوت_ماك_وبيراتورس_سينجل": "autogen.pkg.func_ewt.make_operators_single",
    "اوتوجين_بكج_فونك_يوت_مولتيبلي_كوم_ماتريكس": "autogen.pkg.func_ewt.multiply_cum_matrix",
    "اوتوجين_بكج_فونك_يوت_نورمال_وردير": "autogen.pkg.func_ewt.normal_order",
    "اوتوجين_بكج_فونك_يوت_نورمال_وردير_ادف": "autogen.pkg.func_ewt.normal_order_adv",
    "اوتوجين_بكج_فونك_يوت_وبيراتور": "autogen.pkg.func_ewt.operator",
    "اوتوجين_بكج_فونك_يوت_يفالوات": "autogen.pkg.func_ewt.evaluate",
    "اوتوجين_بكج_فونك_يوت_يكواليتي_تشيك": "autogen.pkg.func_ewt.equality_check",
    "اوتوجين_بكج_فيكس_وف_فيكس_كون": "autogen.pkg.fix_uv.fix_con",
    "اوتوجين_بكج_فيوت_يوت": "autogen.pkg.fewt.ewt",
    "اوتوجين_بكج_ماك_ك_ماك_ك": "autogen.pkg.make_c.make_c",
    "اوتوجين_ديبوج_جينيرال_تيرم": "autogen.debug.general_term",
    "اوتوجين_ديبوج_شغّل_ديبوج": "autogen.debug.run_debug",
    "اوتوجين_ليبراري_التالي_وب_التالي_وب": "autogen.library.next_op.next_op",
    "اوتوجين_ليبراري_برينت_تيرمس_برينت_تيرمس": "autogen.library.print_terms.print_terms",
    "اوتوجين_ليبراري_برينت_تيرمس_كلين_قائمة": "autogen.library.print_terms.clean_list",
    "اوتوجين_ليبراري_برينت_وب_برينت_وب": "autogen.library.print_op.print_op",
    "اوتوجين_ليبراري_بيك_بيك": "autogen.library.pick.pick",
    "اوتوجين_ليبراري_بيك_بيك_تيست": "autogen.library.pick.pick_test",
    "اوتوجين_ليبراري_تشانج_تيرمس_تشانج_تيرمس_1": "autogen.library.change_terms.change_terms1",
    "اوتوجين_ليبراري_جزء_من_جزء_من": "autogen.library.part_of.part_of",
    "اوتوجين_ليبراري_رن_كوم_رانك": "autogen.library.rn_comm.rank",
    "اوتوجين_ليبراري_رن_كوم_سيليكت_ر": "autogen.library.rn_comm.select_r",
    "اوتوجين_ليبراري_رن_كوم_سيليكت_ن": "autogen.library.rn_comm.select_n",
    "اوتوجين_ليبراري_سبيسيال_كونديتيونس_إنشاء_طبّق": "autogen.library.special_conditions.create_map",
    "اوتوجين_ليبراري_سبيسيال_كونديتيونس_إنشاء_طبّق_2": "autogen.library.special_conditions.create_map2",
    "اوتوجين_ليبراري_سبيسيال_كونديتيونس_ستارتيكويف_كوند": "autogen.library.special_conditions.startequiv_cond",
    "اوتوجين_ليبراري_سبيسيال_كونديتيونس_نون_يكويفوب": "autogen.library.special_conditions.non_equivop",
    "اوتوجين_ليبراري_سبيسيال_كونديتيونس_نون_يكويفوب_2": "autogen.library.special_conditions.non_equivop2",
    "اوتوجين_ليبراري_سيجن_فونكتيون_التالي_وب": "autogen.library.sign_function.next_op",
    "اوتوجين_ليبراري_سيجن_فونكتيون_جد": "autogen.library.sign_function.find",
    "اوتوجين_ليبراري_سيجن_فونكتيون_كاونتلوبس": "autogen.library.sign_function.countloops",
    "اوتوجين_ليبراري_سيجن_فونكتيون_كاونثوليس": "autogen.library.sign_function.countholes",
    "اوتوجين_ليبراري_سيجن_فونكتيون_ليفيل_3_سيجن": "autogen.library.sign_function.level3_sign",
    "اوتوجين_ليبراري_فول_كون_فول_تيرمس": "autogen.library.full_con.full_terms",
    "اوتوجين_ليبراري_فول_كون_فول_كون": "autogen.library.full_con.full_con",
    "اوتوجين_ليبراري_فونكتيون_سمال_بيك": "autogen.library.function_small.pick",
    "اوتوجين_ليبراري_فونكتيون_سمال_جيف_بوس": "autogen.library.function_small.give_pos",
    "اوتوجين_ليبراري_فونكتيون_سمال_كويف_السين": "autogen.library.function_small.coeff_allseen",
    "اوتوجين_ليبراري_فونكتيونس_بيرموت": "autogen.library.functions.permute",
    "اوتوجين_ليبراري_فونكتيونس_سواب": "autogen.library.functions.swap",
    "اوتوجين_ليبراري_فونكتيونس_مين_1": "autogen.library.functions.main1",
    "اوتوجين_ليبراري_كاس_سيليكت_ساميوبيراتوركاس_ادتيرمس": "autogen.library.case_select.sameoperatorcase_addterms",
    "اوتوجين_ليبراري_كاس_سيليكت_نو_كونيكتيون": "autogen.library.case_select.no_connection",
    "اوتوجين_ليبراري_كاس_سيليكت_نوت_كونيكتيد": "autogen.library.case_select.not_connected",
    "اوتوجين_ليبراري_كلاس_بوس_بوس": "autogen.library.class_pos.pos",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم": "autogen.library.class_term.term",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_برينت_تيرم": "autogen.library.class_term.term.print_term",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_برينت_لاتيكس": "autogen.library.class_term.term.print_latex",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_بويلد_طبّق_ورج": "autogen.library.class_term.term.build_map_org",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_دومي_تشيك": "autogen.library.class_term.term.dummy_check",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_كبر_كستم": "autogen.library.class_term.term.cpre_cstm",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_كومبار": "autogen.library.class_term.term.compare",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_كومبريس": "autogen.library.class_term.term.compress",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_كوند_كونت": "autogen.library.class_term.term.cond_cont",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_مابينج": "autogen.library.class_term.term.mapping",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_نوع": "autogen.library.class_term.term.type",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_هل_دومي": "autogen.library.class_term.term.is_dummy",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_يسا": "autogen.library.class_term.term.isa",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_يسب": "autogen.library.class_term.term.isp",
    "اوتوجين_ليبراري_كلاس_تيرم_تيرم_يسي": "autogen.library.class_term.term.isi",
    "اوتوجين_ليبراري_كلاس_لارج_وبيراتور_لارج_وبيراتور": "autogen.library.class_large_operator.large_operator",
    "اوتوجين_ليبراري_كومبار_ارورك": "autogen.library.compare.arrowwork",
    "اوتوجين_ليبراري_كومبار_باكوب_ارورك": "autogen.library.compare_backup.arrowwork",
    "اوتوجين_ليبراري_كومبار_باكوب_بيك": "autogen.library.compare_backup.pick",
    "اوتوجين_ليبراري_كومبار_باكوب_جد_يند": "autogen.library.compare_backup.find_ind",
    "اوتوجين_ليبراري_كومبار_باكوب_جو_جد": "autogen.library.compare_backup.go_find",
    "اوتوجين_ليبراري_كومبار_باكوب_جو_فوروارد": "autogen.library.compare_backup.go_forward",
    "اوتوجين_ليبراري_كومبار_باكوب_جوجل": "autogen.library.compare_backup.juggle",
    "اوتوجين_ليبراري_كومبار_باكوب_سواب": "autogen.library.compare_backup.swap",
    "اوتوجين_ليبراري_كومبار_باكوب_طابق": "autogen.library.compare_backup.match",
    "اوتوجين_ليبراري_كومبار_باكوب_كومبار": "autogen.library.compare_backup.compare",
    "اوتوجين_ليبراري_كومبار_باكوب_كويف_سين": "autogen.library.compare_backup.coeff_seen",
    "اوتوجين_ليبراري_كومبار_باكوب_ليفيل_1": "autogen.library.compare_backup.level1",
    "اوتوجين_ليبراري_كومبار_باكوب_ليفيل_2": "autogen.library.compare_backup.level2",
    "اوتوجين_ليبراري_كومبار_باكوب_ليفيل_3": "autogen.library.compare_backup.level3",
    "اوتوجين_ليبراري_كومبار_باكوب_ليفيل_4": "autogen.library.compare_backup.level4",
    "اوتوجين_ليبراري_كومبار_باكوب_ليفيل_5": "autogen.library.compare_backup.level5",
    "اوتوجين_ليبراري_كومبار_باكوب_هيبيت": "autogen.library.compare_backup.heapit",
    "اوتوجين_ليبراري_كومبار_باكوب_ونسي": "autogen.library.compare_backup.unsee",
    "اوتوجين_ليبراري_كومبار_باكوب_يند": "autogen.library.compare_backup.ind",
    "اوتوجين_ليبراري_كومبار_بيك": "autogen.library.compare.pick",
    "اوتوجين_ليبراري_كومبار_تيست_إنشاء_ماتريسيس": "autogen.library.compare_test.create_matrices",
    "اوتوجين_ليبراري_كومبار_تيست_اوتسيد_إنشاء_ماتريسيس": "autogen.library.compare_test_outside.create_matrices",
    "اوتوجين_ليبراري_كومبار_تيست_اوتسيد_كومبار": "autogen.library.compare_test_outside.compare",
    "اوتوجين_ليبراري_كومبار_تيست_اوتسيد_ليفيل_1": "autogen.library.compare_test_outside.level1",
    "اوتوجين_ليبراري_كومبار_تيست_كومبار": "autogen.library.compare_test.compare",
    "اوتوجين_ليبراري_كومبار_تيست_ليفيل_1": "autogen.library.compare_test.level1",
    "اوتوجين_ليبراري_كومبار_جد_يند": "autogen.library.compare.find_ind",
    "اوتوجين_ليبراري_كومبار_جو_جد": "autogen.library.compare.go_find",
    "اوتوجين_ليبراري_كومبار_جو_فوروارد": "autogen.library.compare.go_forward",
    "اوتوجين_ليبراري_كومبار_جوجل": "autogen.library.compare.juggle",
    "اوتوجين_ليبراري_كومبار_سواب": "autogen.library.compare.swap",
    "اوتوجين_ليبراري_كومبار_طابق": "autogen.library.compare.match",
    "اوتوجين_ليبراري_كومبار_فونكتيونس_2_بوسيتيونتشانج": "autogen.library.compare_functions2.positionchange",
    "اوتوجين_ليبراري_كومبار_فونكتيونس_2_بيرموت_ماتريكس_تشيك": "autogen.library.compare_functions2.permute_matrix_check",
    "اوتوجين_ليبراري_كومبار_فونكتيونس_بيرموت_ماتريكس_تشيك": "autogen.library.compare_functions.permute_matrix_check",
    "اوتوجين_ليبراري_كومبار_فونكتيونس_بيرموتاتيون_تشيك": "autogen.library.compare_functions.permutation_check",
    "اوتوجين_ليبراري_كومبار_فونكتيونس_سواب": "autogen.library.compare_functions.swap",
    "اوتوجين_ليبراري_كومبار_فونكتيونس_ليفيل_2": "autogen.library.compare_functions.level2",
    "اوتوجين_ليبراري_كومبار_فونكتيونس_هيبيت": "autogen.library.compare_functions.heapit",
    "اوتوجين_ليبراري_كومبار_كومبار": "autogen.library.compare.compare",
    "اوتوجين_ليبراري_كومبار_كويف_سين": "autogen.library.compare.coeff_seen",
    "اوتوجين_ليبراري_كومبار_ليفيل_1": "autogen.library.compare.level1",
    "اوتوجين_ليبراري_كومبار_ليفيل_2": "autogen.library.compare.level2",
    "اوتوجين_ليبراري_كومبار_ليفيل_3": "autogen.library.compare.level3",
    "اوتوجين_ليبراري_كومبار_ليفيل_4": "autogen.library.compare.level4",
    "اوتوجين_ليبراري_كومبار_ليفيل_5": "autogen.library.compare.level5",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_ارورك": "autogen.library.compare_level5.arrowwork",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_بيك": "autogen.library.compare_level5.pick",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_جد_يند": "autogen.library.compare_level5.find_ind",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_جو_جد": "autogen.library.compare_level5.go_find",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_جو_فوروارد": "autogen.library.compare_level5.go_forward",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_جوجل": "autogen.library.compare_level5.juggle",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_سواب": "autogen.library.compare_level5.swap",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_طابق": "autogen.library.compare_level5.match",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_كومبار": "autogen.library.compare_level5.compare",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_كويف_سين": "autogen.library.compare_level5.coeff_seen",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_ليفيل_1": "autogen.library.compare_level5.level1",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_ليفيل_2": "autogen.library.compare_level5.level2",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_ليفيل_3": "autogen.library.compare_level5.level3",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_ليفيل_4": "autogen.library.compare_level5.level4",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_ليفيل_5": "autogen.library.compare_level5.level5",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_هيبيت": "autogen.library.compare_level5.heapit",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_ونسي": "autogen.library.compare_level5.unsee",
    "اوتوجين_ليبراري_كومبار_ليفيل_5_يند": "autogen.library.compare_level5.ind",
    "اوتوجين_ليبراري_كومبار_هيبيت": "autogen.library.compare.heapit",
    "اوتوجين_ليبراري_كومبار_وفيرال_2_كومبار_ينفيلوب": "autogen.library.compare_overall2.compare_envelope",
    "اوتوجين_ليبراري_كومبار_وفيرال_كومبار_ينفيلوب": "autogen.library.compare_overall.compare_envelope",
    "اوتوجين_ليبراري_كومبار_ونسي": "autogen.library.compare.unsee",
    "اوتوجين_ليبراري_كومبار_يند": "autogen.library.compare.ind",
    "اوتوجين_ليبراري_كومبار_ينفيلوب_كومبار_ينفيلوب": "autogen.library.compare_envelope.compare_envelope",
    "اوتوجين_ليبراري_كونفيرت_بقر_أضف_قاموس": "autogen.library.convert_pqr.add_dict",
    "اوتوجين_ليبراري_كونفيرت_بقر_احذف_وب_فروم_مجموع": "autogen.library.convert_pqr.delete_op_from_sum",
    "اوتوجين_ليبراري_كونفيرت_بقر_بقر_بريسينت": "autogen.library.convert_pqr.pqr_present",
    "اوتوجين_ليبراري_كونفيرت_بقر_تشانج_مجموع": "autogen.library.convert_pqr.change_sum",
    "اوتوجين_ليبراري_كونفيرت_بقر_تشانج_وب": "autogen.library.convert_pqr.change_op",
    "اوتوجين_ليبراري_كونفيرت_بقر_كونفيرت": "autogen.library.convert_pqr.convert",
    "اوتوجين_ليبراري_كونفيرت_بقر_كونفيرت_بقر": "autogen.library.convert_pqr.convert_pqr",
    "اوتوجين_ليبراري_كونفيرت_بقر_كونفيرت_سينجل": "autogen.library.convert_pqr.convert_single",
    "اوتوجين_ليبراري_كونفيرت_بقر_يا_حد": "autogen.library.convert_pqr.ia_limit",
    "اوتوجين_ليبراري_ماك_وب_عدد_قائمة": "autogen.library.make_op.count_list",
    "اوتوجين_ليبراري_ماك_وب_ماك_وب": "autogen.library.make_op.make_op",
    "اوتوجين_ليبراري_ماك_وب_يوش_MBP_عدد_قائمة": "autogen.library.make_op_Ayush_MBP.count_list",
    "اوتوجين_ليبراري_ماك_وب_يوش_MBP_ماك_وب": "autogen.library.make_op_Ayush_MBP.make_op",
    "اوتوجين_ليبراري_متماثل_سيم": "autogen.library.symmetric.symm",
    "اوتوجين_ليبراري_متماثل_فريد": "autogen.library.symmetric.unique",
    "اوتوجين_ليبراري_متماثل_قسّم_تيرم": "autogen.library.symmetric.split_term",
    "اوتوجين_ليبراري_ه_ثيرد_بريسينت": "autogen.library.h_third.present",
    "اوتوجين_ليبراري_ه_ثيرد_سيليكت": "autogen.library.h_third.select",
    "اوتوجين_ليبراري_ه_ثيرد_سيليكت_هثيرد": "autogen.library.h_third.select_hthird",
    "اوتوجين_ليبراري_ه_ثيرد_كالرانك": "autogen.library.h_third.calrank",
    "اوتوجين_ليبراري_ه_ثيرد_نو_كونيكتيون": "autogen.library.h_third.no_connection",
    "اوتوجين_ليبراري_ه_ثيرد_يسداوبليكس": "autogen.library.h_third.isdoubleex",
    "اوتوجين_ليبراري_ه_ثيرد_يسينجليكس": "autogen.library.h_third.issingleex",
    "اوتوجين_ليبراري_يق_82_يق": "autogen.library.eq82.eq",
    "اوتوجين_ليبراري_يق_82_يق_81": "autogen.library.eq82.eq81",
    "اوتوجين_ليبراري_يق_82_يق_82": "autogen.library.eq82.eq82",
    "اوتوجين_ليبراري_يق_8_يق": "autogen.library.eq8.eq",
    "اوتوجين_ليبراري_يق_8_يق_8": "autogen.library.eq8.eq8",
    "اوتوجين_ليبراري_يق_8_يق_81": "autogen.library.eq8.eq81",
    "اوتوجين_ليبراري_يق_8_يق_821": "autogen.library.eq8.eq821",
    "اوتوجين_مين_تولس_دريف_3_دريفير": "autogen.main_tools.driv3.driver",
    "اوتوجين_مين_تولس_ضرب_برود": "autogen.main_tools.product.prod",
    "اوتوجين_مين_تولس_كوموتاتور_كوم": "autogen.main_tools.commutator.comm",
    "اوتوجين_مين_تولس_مولتي_كونت_ارانج": "autogen.main_tools.multi_cont.arrange",
    "اوتوجين_مين_تولس_مولتي_كونت_سب_مولتي": "autogen.main_tools.multi_cont.sp_multi",
    "اوتوجين_مين_تولس_مولتي_كونت_مولتي_كونت": "autogen.main_tools.multi_cont.multi_cont",
}

AUTOGEN_WICK_CONSTS = {
}

IMPORT_MODULES = ['autogen', 'autogen.debug', 'autogen.library.case_select', 'autogen.library.change_terms', 'autogen.library.class_large_operator', 'autogen.library.class_pos', 'autogen.library.class_term', 'autogen.library.compare', 'autogen.library.compare_backup', 'autogen.library.compare_envelope', 'autogen.library.compare_functions', 'autogen.library.compare_functions2', 'autogen.library.compare_level5', 'autogen.library.compare_overall', 'autogen.library.compare_overall2', 'autogen.library.compare_test', 'autogen.library.compare_test_outside', 'autogen.library.convert_pqr', 'autogen.library.eq8', 'autogen.library.eq82', 'autogen.library.full_con', 'autogen.library.function_small', 'autogen.library.functions', 'autogen.library.h_third', 'autogen.library.make_op', 'autogen.library.make_op_Ayush_MBP', 'autogen.library.next_op', 'autogen.library.part_of', 'autogen.library.pick', 'autogen.library.print_op', 'autogen.library.print_terms', 'autogen.library.rn_comm', 'autogen.library.sign_function', 'autogen.library.special_conditions', 'autogen.library.symmetric', 'autogen.main_tools.commutator', 'autogen.main_tools.driv3', 'autogen.main_tools.multi_cont', 'autogen.main_tools.product', 'autogen.pkg.fewt', 'autogen.pkg.fix_uv', 'autogen.pkg.func_ewt', 'autogen.pkg.make_c', 'autogen.pkg.parity', 'autogen.pkg.returnop']
IMPORT_CHECK = r"(?<![\w.])(?:autogen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTOGEN_WICK_HELP = [
    "# autogen_wick - مكتبة autogen للغة APL",
]

_AUTOGEN_WICK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _autogen_wick_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTOGEN_WICK_CONSTS:
        return AUTOGEN_WICK_CONSTS[word]
    if word in AUTOGEN_WICK_FUNCS:
        return AUTOGEN_WICK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTOGEN_WICK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTOGEN_WICK_TOKEN.sub(_autogen_wick_replace, text)
