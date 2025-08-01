import logging
from odoo import models, fields, api, _
from odoo.exceptions import UserError
import math
import json
_logger = logging.getLogger(__name__)

class ConsolidateBom(models.Model):
    _name = "consolidate.bom.worksheet"
    _description = 'Consolidated BOM Sheet'
    _rec_name = "finished_product_id"
    _inherit = ['mail.thread']

    name = fields.Char()
    finished_product_id = fields.Many2one('product.template', string="Components", required=True)
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('to approve', 'To Approve'),
        ('reject', 'Rejected'),
        ('approved', 'Approved'),
    ], string='Status', readonly=True, index=True, copy=False, default='draft', tracking=True)
    
    routing_id = fields.Many2one('mrp.routing', string="Routing", required=True)
    company_id = fields.Many2one('res.company', string="Company", default=lambda self: self.env.company)
    quantity = fields.Float(string="Quantity", required=True, default=1.0)
    variant_count = fields.Integer(string="Total Variant")
    bom_ids = fields.Many2many('mrp.bom',copy=False)    
    # tab wise product category view fields 
    fabric_category_ids = fields.Many2many('product.category', string="Fabric Category", relation='fabric_category_rel',copy=False)
    accessories_category_ids = fields.Many2many('product.category', string="Accessories Category", relation='accessories_category_rel',copy=False)
    thread_category_ids = fields.Many2many('product.category', string="Thread Category", relation='thread_category_ids',copy=False)
    packing_material_category_ids = fields.Many2many('product.category', string="Packing Material Category", relation='packing_material_category_ids',copy=False)
    
    consumption_operation_ids = fields.Many2many('operation.name.master', string="Consuption operation")
    
    # Amendment fields
    amendment_count = fields.Integer(string="Amendment Count", default=0, readonly=True)
    amendment_history_ids = fields.One2many('consolidate.bom.amendment', 'worksheet_id', string="Amendment History")
    is_amended = fields.Boolean(string="Is Amended", default=False, readonly=True)

    create_done = fields.Boolean(copy=True)
    # all row_product_id fields should be commented or removed on next deployment#
    ##############################################################################
    row_product_id_1 = fields.Many2one('product.product', string="Variant 1")
    row_product_id_2 = fields.Many2one('product.product', string="Variant 2")
    row_product_id_3 = fields.Many2one('product.product', string="Variant 3")
    row_product_id_4 = fields.Many2one('product.product', string="Variant 4")
    row_product_id_5 = fields.Many2one('product.product', string="Variant 5")
    row_product_id_6 = fields.Many2one('product.product', string="Variant 6")
    row_product_id_7 = fields.Many2one('product.product', string="Variant 7")
    row_product_id_8 = fields.Many2one('product.product', string="Variant 8")
    row_product_id_9 = fields.Many2one('product.product', string="Variant 9")
    row_product_id_10 = fields.Many2one('product.product', string="Variant 10")

    row_product_id_11 = fields.Many2one('product.product', string="Variant 11")
    row_product_id_12 = fields.Many2one('product.product', string="Variant 12")
    row_product_id_13 = fields.Many2one('product.product', string="Variant 13")
    row_product_id_14 = fields.Many2one('product.product', string="Variant 14")
    row_product_id_15 = fields.Many2one('product.product', string="Variant 15")
    row_product_id_16 = fields.Many2one('product.product', string="Variant 16")
    row_product_id_17 = fields.Many2one('product.product', string="Variant 17")
    row_product_id_18 = fields.Many2one('product.product', string="Variant 18")
    row_product_id_19 = fields.Many2one('product.product', string="Variant 19")
    row_product_id_20 = fields.Many2one('product.product', string="Variant 20")

    row_product_id_21 = fields.Many2one('product.product', string="Variant 21")
    row_product_id_22 = fields.Many2one('product.product', string="Variant 22")
    row_product_id_23 = fields.Many2one('product.product', string="Variant 23")
    row_product_id_24 = fields.Many2one('product.product', string="Variant 24")
    row_product_id_25 = fields.Many2one('product.product', string="Variant 25")
    row_product_id_26 = fields.Many2one('product.product', string="Variant 26")
    row_product_id_27 = fields.Many2one('product.product', string="Variant 27")
    row_product_id_28 = fields.Many2one('product.product', string="Variant 28")
    row_product_id_29 = fields.Many2one('product.product', string="Variant 29")
    row_product_id_30 = fields.Many2one('product.product', string="Variant 30")

    row_product_id_31 = fields.Many2one('product.product', string="Variant 31")
    row_product_id_32 = fields.Many2one('product.product', string="Variant 32")
    row_product_id_33 = fields.Many2one('product.product', string="Variant 33")
    row_product_id_34 = fields.Many2one('product.product', string="Variant 34")
    row_product_id_35 = fields.Many2one('product.product', string="Variant 35")
    row_product_id_36 = fields.Many2one('product.product', string="Variant 36")
    row_product_id_37 = fields.Many2one('product.product', string="Variant 37")
    row_product_id_38 = fields.Many2one('product.product', string="Variant 38")
    row_product_id_39 = fields.Many2one('product.product', string="Variant 39")
    row_product_id_40 = fields.Many2one('product.product', string="Variant 40")

    row_product_id_41 = fields.Many2one('product.product', string="Variant 41")
    row_product_id_42 = fields.Many2one('product.product', string="Variant 42")
    row_product_id_43 = fields.Many2one('product.product', string="Variant 43")
    row_product_id_44 = fields.Many2one('product.product', string="Variant 44")
    row_product_id_45 = fields.Many2one('product.product', string="Variant 45")
    row_product_id_46 = fields.Many2one('product.product', string="Variant 46")
    row_product_id_47 = fields.Many2one('product.product', string="Variant 47")
    row_product_id_48 = fields.Many2one('product.product', string="Variant 48")
    row_product_id_49 = fields.Many2one('product.product', string="Variant 49")
    row_product_id_50 = fields.Many2one('product.product', string="Variant 50")
    ###############################################################################
    ###############################################################################
    row_1 = fields.Boolean(string="Use Row 1")
    row_2 = fields.Boolean(string="Use Row 2")
    row_3 = fields.Boolean(string="Use Row 3")
    row_4 = fields.Boolean(string="Use Row 4")
    row_5 = fields.Boolean(string="Use Row 5")
    row_6 = fields.Boolean(string="Use Row 6")
    row_7 = fields.Boolean(string="Use Row 7")
    row_8 = fields.Boolean(string="Use Row 8")
    row_9 = fields.Boolean(string="Use Row 9")
    row_10 = fields.Boolean(string="Use Row 10")

    row_11 = fields.Boolean(string="Use Row 11")
    row_12 = fields.Boolean(string="Use Row 12")
    row_13 = fields.Boolean(string="Use Row 13")
    row_14 = fields.Boolean(string="Use Row 14")
    row_15 = fields.Boolean(string="Use Row 15")
    row_16 = fields.Boolean(string="Use Row 16")
    row_17 = fields.Boolean(string="Use Row 17")
    row_18 = fields.Boolean(string="Use Row 18")
    row_19 = fields.Boolean(string="Use Row 19")
    row_20 = fields.Boolean(string="Use Row 20")

    row_21 = fields.Boolean(string="Use Row 21")
    row_22 = fields.Boolean(string="Use Row 22")
    row_23 = fields.Boolean(string="Use Row 23")
    row_24 = fields.Boolean(string="Use Row 24")
    row_25 = fields.Boolean(string="Use Row 25")
    row_26 = fields.Boolean(string="Use Row 26")
    row_27 = fields.Boolean(string="Use Row 27")
    row_28 = fields.Boolean(string="Use Row 28")
    row_29 = fields.Boolean(string="Use Row 29")
    row_30 = fields.Boolean(string="Use Row 30")

    row_31 = fields.Boolean(string="Use Row 31")
    row_32 = fields.Boolean(string="Use Row 32")
    row_33 = fields.Boolean(string="Use Row 33")
    row_34 = fields.Boolean(string="Use Row 34")
    row_35 = fields.Boolean(string="Use Row 35")
    row_36 = fields.Boolean(string="Use Row 36")
    row_37 = fields.Boolean(string="Use Row 37")
    row_38 = fields.Boolean(string="Use Row 38")
    row_39 = fields.Boolean(string="Use Row 39")
    row_40 = fields.Boolean(string="Use Row 40")

    row_41 = fields.Boolean(string="Use Row 41")
    row_42 = fields.Boolean(string="Use Row 42")
    row_43 = fields.Boolean(string="Use Row 43")
    row_44 = fields.Boolean(string="Use Row 44")
    row_45 = fields.Boolean(string="Use Row 45")
    row_46 = fields.Boolean(string="Use Row 46")
    row_47 = fields.Boolean(string="Use Row 47")
    row_48 = fields.Boolean(string="Use Row 48")
    row_49 = fields.Boolean(string="Use Row 49")
    row_50 = fields.Boolean(string="Use Row 50")

    row_51 = fields.Boolean()
    row_52 = fields.Boolean()
    row_53 = fields.Boolean()
    row_54 = fields.Boolean()
    row_55 = fields.Boolean()
    row_56 = fields.Boolean()
    row_57 = fields.Boolean()
    row_58 = fields.Boolean()
    row_59 = fields.Boolean()
    row_60 = fields.Boolean()
    row_61 = fields.Boolean()
    row_62 = fields.Boolean()
    row_63 = fields.Boolean()
    row_64 = fields.Boolean()
    row_65 = fields.Boolean()
    row_66 = fields.Boolean()
    row_67 = fields.Boolean()
    row_68 = fields.Boolean()
    row_69 = fields.Boolean()
    row_70 = fields.Boolean()
    row_71 = fields.Boolean()
    row_72 = fields.Boolean()
    row_73 = fields.Boolean()
    row_74 = fields.Boolean()
    row_75 = fields.Boolean()
    row_76 = fields.Boolean()
    row_77 = fields.Boolean()
    row_78 = fields.Boolean()
    row_79 = fields.Boolean()
    row_80 = fields.Boolean()
    row_81 = fields.Boolean()
    row_82 = fields.Boolean()
    row_83 = fields.Boolean()
    row_84 = fields.Boolean()
    row_85 = fields.Boolean()
    row_86 = fields.Boolean()
    row_87 = fields.Boolean()
    row_88 = fields.Boolean()
    row_89 = fields.Boolean()
    row_90 = fields.Boolean()
    row_91 = fields.Boolean()
    row_92 = fields.Boolean()
    row_93 = fields.Boolean()
    row_94 = fields.Boolean()
    row_95 = fields.Boolean()
    row_96 = fields.Boolean()
    row_97 = fields.Boolean()
    row_98 = fields.Boolean()
    row_99 = fields.Boolean()
    row_100 = fields.Boolean()
    row_101 = fields.Boolean()
    row_102 = fields.Boolean()
    row_103 = fields.Boolean()
    row_104 = fields.Boolean()
    row_105 = fields.Boolean()
    row_106 = fields.Boolean()
    row_107 = fields.Boolean()
    row_108 = fields.Boolean()
    row_109 = fields.Boolean()
    row_110 = fields.Boolean()
    row_111 = fields.Boolean()
    row_112 = fields.Boolean()
    row_113 = fields.Boolean()
    row_114 = fields.Boolean()
    row_115 = fields.Boolean()
    row_116 = fields.Boolean()
    row_117 = fields.Boolean()
    row_118 = fields.Boolean()
    row_119 = fields.Boolean()
    row_120 = fields.Boolean()
    row_121 = fields.Boolean()
    row_122 = fields.Boolean()
    row_123 = fields.Boolean()
    row_124 = fields.Boolean()
    row_125 = fields.Boolean()
    row_126 = fields.Boolean()
    row_127 = fields.Boolean()
    row_128 = fields.Boolean()
    row_129 = fields.Boolean()
    row_130 = fields.Boolean()
    row_131 = fields.Boolean()
    row_132 = fields.Boolean()
    row_133 = fields.Boolean()
    row_134 = fields.Boolean()
    row_135 = fields.Boolean()
    row_136 = fields.Boolean()
    row_137 = fields.Boolean()
    row_138 = fields.Boolean()
    row_139 = fields.Boolean()
    row_140 = fields.Boolean()
    row_141 = fields.Boolean()
    row_142 = fields.Boolean()
    row_143 = fields.Boolean()
    row_144 = fields.Boolean()
    row_145 = fields.Boolean()
    row_146 = fields.Boolean()
    row_147 = fields.Boolean()
    row_148 = fields.Boolean()
    row_149 = fields.Boolean()
    row_150 = fields.Boolean()
    row_151 = fields.Boolean()
    row_152 = fields.Boolean()
    row_153 = fields.Boolean()
    row_154 = fields.Boolean()
    row_155 = fields.Boolean()
    row_156 = fields.Boolean()
    row_157 = fields.Boolean()
    row_158 = fields.Boolean()
    row_159 = fields.Boolean()
    row_160 = fields.Boolean()
    row_161 = fields.Boolean()
    row_162 = fields.Boolean()
    row_163 = fields.Boolean()
    row_164 = fields.Boolean()
    row_165 = fields.Boolean()
    row_166 = fields.Boolean()
    row_167 = fields.Boolean()
    row_168 = fields.Boolean()
    row_169 = fields.Boolean()
    row_170 = fields.Boolean()
    row_171 = fields.Boolean()
    row_172 = fields.Boolean()
    row_173 = fields.Boolean()
    row_174 = fields.Boolean()
    row_175 = fields.Boolean()
    row_176 = fields.Boolean()
    row_177 = fields.Boolean()
    row_178 = fields.Boolean()
    row_179 = fields.Boolean()
    row_180 = fields.Boolean()
    row_181 = fields.Boolean()
    row_182 = fields.Boolean()
    row_183 = fields.Boolean()
    row_184 = fields.Boolean()
    row_185 = fields.Boolean()
    row_186 = fields.Boolean()
    row_187 = fields.Boolean()
    row_188 = fields.Boolean()
    row_189 = fields.Boolean()
    row_190 = fields.Boolean()
    row_191 = fields.Boolean()
    row_192 = fields.Boolean()
    row_193 = fields.Boolean()
    row_194 = fields.Boolean()
    row_195 = fields.Boolean()
    row_196 = fields.Boolean()
    row_197 = fields.Boolean()
    row_198 = fields.Boolean()
    row_199 = fields.Boolean()
    row_200 = fields.Boolean()
    row_201 = fields.Boolean()
    row_202 = fields.Boolean()
    row_203 = fields.Boolean()
    row_204 = fields.Boolean()
    row_205 = fields.Boolean()
    row_206 = fields.Boolean()
    row_207 = fields.Boolean()
    row_208 = fields.Boolean()
    row_209 = fields.Boolean()
    row_210 = fields.Boolean()
    row_211 = fields.Boolean()
    row_212 = fields.Boolean()
    row_213 = fields.Boolean()
    row_214 = fields.Boolean()
    row_215 = fields.Boolean()
    row_216 = fields.Boolean()
    row_217 = fields.Boolean()
    row_218 = fields.Boolean()
    row_219 = fields.Boolean()
    row_220 = fields.Boolean()
    row_221 = fields.Boolean()
    row_222 = fields.Boolean()
    row_223 = fields.Boolean()
    row_224 = fields.Boolean()
    row_225 = fields.Boolean()
    row_226 = fields.Boolean()
    row_227 = fields.Boolean()
    row_228 = fields.Boolean()
    row_229 = fields.Boolean()
    row_230 = fields.Boolean()
    row_231 = fields.Boolean()
    row_232 = fields.Boolean()
    row_233 = fields.Boolean()
    row_234 = fields.Boolean()
    row_235 = fields.Boolean()
    row_236 = fields.Boolean()
    row_237 = fields.Boolean()
    row_238 = fields.Boolean()
    row_239 = fields.Boolean()
    row_240 = fields.Boolean()
    row_241 = fields.Boolean()
    row_242 = fields.Boolean()
    row_243 = fields.Boolean()
    row_244 = fields.Boolean()
    row_245 = fields.Boolean()
    row_246 = fields.Boolean()
    row_247 = fields.Boolean()
    row_248 = fields.Boolean()
    row_249 = fields.Boolean()
    row_250 = fields.Boolean()
    row_251 = fields.Boolean()
    row_252 = fields.Boolean()
    row_253 = fields.Boolean()
    row_254 = fields.Boolean()
    row_255 = fields.Boolean()
    row_256 = fields.Boolean()
    row_257 = fields.Boolean()
    row_258 = fields.Boolean()
    row_259 = fields.Boolean()
    row_260 = fields.Boolean()
    row_261 = fields.Boolean()
    row_262 = fields.Boolean()
    row_263 = fields.Boolean()
    row_264 = fields.Boolean()
    row_265 = fields.Boolean()
    row_266 = fields.Boolean()
    row_267 = fields.Boolean()
    row_268 = fields.Boolean()
    row_269 = fields.Boolean()
    row_270 = fields.Boolean()
    row_271 = fields.Boolean()
    row_272 = fields.Boolean()
    row_273 = fields.Boolean()
    row_274 = fields.Boolean()
    row_275 = fields.Boolean()
    row_276 = fields.Boolean()
    row_277 = fields.Boolean()
    row_278 = fields.Boolean()
    row_279 = fields.Boolean()
    row_280 = fields.Boolean()
    row_281 = fields.Boolean()
    row_282 = fields.Boolean()
    row_283 = fields.Boolean()
    row_284 = fields.Boolean()
    row_285 = fields.Boolean()
    row_286 = fields.Boolean()
    row_287 = fields.Boolean()
    row_288 = fields.Boolean()
    row_289 = fields.Boolean()
    row_290 = fields.Boolean()
    row_291 = fields.Boolean()
    row_292 = fields.Boolean()
    row_293 = fields.Boolean()
    row_294 = fields.Boolean()
    row_295 = fields.Boolean()
    row_296 = fields.Boolean()
    row_297 = fields.Boolean()
    row_298 = fields.Boolean()
    row_299 = fields.Boolean()
    row_300 = fields.Boolean()

    #Update 300 to 500 rows
    row_301 = fields.Boolean()
    row_302 = fields.Boolean()
    row_303 = fields.Boolean()
    row_304 = fields.Boolean()
    row_305 = fields.Boolean()
    row_306 = fields.Boolean()
    row_307 = fields.Boolean()
    row_308 = fields.Boolean()
    row_309 = fields.Boolean()
    row_310 = fields.Boolean()
    row_311 = fields.Boolean()
    row_312 = fields.Boolean()
    row_313 = fields.Boolean()
    row_314 = fields.Boolean()
    row_315 = fields.Boolean()
    row_316 = fields.Boolean()
    row_317 = fields.Boolean()
    row_318 = fields.Boolean()
    row_319 = fields.Boolean()
    row_320 = fields.Boolean()
    row_321 = fields.Boolean()
    row_322 = fields.Boolean()
    row_323 = fields.Boolean()
    row_324 = fields.Boolean()
    row_325 = fields.Boolean()
    row_326 = fields.Boolean()
    row_327 = fields.Boolean()
    row_328 = fields.Boolean()
    row_329 = fields.Boolean()
    row_330 = fields.Boolean()
    row_331 = fields.Boolean()
    row_332 = fields.Boolean()
    row_333 = fields.Boolean()
    row_334 = fields.Boolean()
    row_335 = fields.Boolean()
    row_336 = fields.Boolean()
    row_337 = fields.Boolean()
    row_338 = fields.Boolean()
    row_339 = fields.Boolean()
    row_340 = fields.Boolean()
    row_341 = fields.Boolean()
    row_342 = fields.Boolean()
    row_343 = fields.Boolean()
    row_344 = fields.Boolean()
    row_345 = fields.Boolean()
    row_346 = fields.Boolean()
    row_347 = fields.Boolean()
    row_348 = fields.Boolean()
    row_349 = fields.Boolean()
    row_350 = fields.Boolean()
    row_351 = fields.Boolean()
    row_352 = fields.Boolean()
    row_353 = fields.Boolean()
    row_354 = fields.Boolean()
    row_355 = fields.Boolean()
    row_356 = fields.Boolean()
    row_357 = fields.Boolean()
    row_358 = fields.Boolean()
    row_359 = fields.Boolean()
    row_360 = fields.Boolean()
    row_361 = fields.Boolean()
    row_362 = fields.Boolean()
    row_363 = fields.Boolean()
    row_364 = fields.Boolean()
    row_365 = fields.Boolean()
    row_366 = fields.Boolean()
    row_367 = fields.Boolean()
    row_368 = fields.Boolean()
    row_369 = fields.Boolean()
    row_370 = fields.Boolean()
    row_371 = fields.Boolean()
    row_372 = fields.Boolean()
    row_373 = fields.Boolean()
    row_374 = fields.Boolean()
    row_375 = fields.Boolean()
    row_376 = fields.Boolean()
    row_377 = fields.Boolean()
    row_378 = fields.Boolean()
    row_379 = fields.Boolean()
    row_380 = fields.Boolean()
    row_381 = fields.Boolean()
    row_382 = fields.Boolean()
    row_383 = fields.Boolean()
    row_384 = fields.Boolean()
    row_385 = fields.Boolean()
    row_386 = fields.Boolean()
    row_387 = fields.Boolean()
    row_388 = fields.Boolean()
    row_389 = fields.Boolean()
    row_390 = fields.Boolean()
    row_391 = fields.Boolean()
    row_392 = fields.Boolean()
    row_393 = fields.Boolean()
    row_394 = fields.Boolean()
    row_395 = fields.Boolean()
    row_396 = fields.Boolean()
    row_397 = fields.Boolean()
    row_398 = fields.Boolean()
    row_399 = fields.Boolean()
    row_400 = fields.Boolean()
    row_401 = fields.Boolean()
    row_402 = fields.Boolean()
    row_403 = fields.Boolean()
    row_404 = fields.Boolean()
    row_405 = fields.Boolean()
    row_406 = fields.Boolean()
    row_407 = fields.Boolean()
    row_408 = fields.Boolean()
    row_409 = fields.Boolean()
    row_410 = fields.Boolean()
    row_411 = fields.Boolean()
    row_412 = fields.Boolean()
    row_413 = fields.Boolean()
    row_414 = fields.Boolean()
    row_415 = fields.Boolean()
    row_416 = fields.Boolean()
    row_417 = fields.Boolean()
    row_418 = fields.Boolean()
    row_419 = fields.Boolean()
    row_420 = fields.Boolean()
    row_421 = fields.Boolean()
    row_422 = fields.Boolean()
    row_423 = fields.Boolean()
    row_424 = fields.Boolean()
    row_425 = fields.Boolean()
    row_426 = fields.Boolean()
    row_427 = fields.Boolean()
    row_428 = fields.Boolean()
    row_429 = fields.Boolean()
    row_430 = fields.Boolean()
    row_431 = fields.Boolean()
    row_432 = fields.Boolean()
    row_433 = fields.Boolean()
    row_434 = fields.Boolean()
    row_435 = fields.Boolean()
    row_436 = fields.Boolean()
    row_437 = fields.Boolean()
    row_438 = fields.Boolean()
    row_439 = fields.Boolean()
    row_440 = fields.Boolean()
    row_441 = fields.Boolean()
    row_442 = fields.Boolean()
    row_443 = fields.Boolean()
    row_444 = fields.Boolean()
    row_445 = fields.Boolean()
    row_446 = fields.Boolean()
    row_447 = fields.Boolean()
    row_448 = fields.Boolean()
    row_449 = fields.Boolean()
    row_450 = fields.Boolean()
    row_451 = fields.Boolean()
    row_452 = fields.Boolean()
    row_453 = fields.Boolean()
    row_454 = fields.Boolean()
    row_455 = fields.Boolean()
    row_456 = fields.Boolean()
    row_457 = fields.Boolean()
    row_458 = fields.Boolean()
    row_459 = fields.Boolean()
    row_460 = fields.Boolean()
    row_461 = fields.Boolean()
    row_462 = fields.Boolean()
    row_463 = fields.Boolean()
    row_464 = fields.Boolean()
    row_465 = fields.Boolean()
    row_466 = fields.Boolean()
    row_467 = fields.Boolean()
    row_468 = fields.Boolean()
    row_469 = fields.Boolean()
    row_470 = fields.Boolean()
    row_471 = fields.Boolean()
    row_472 = fields.Boolean()
    row_473 = fields.Boolean()
    row_474 = fields.Boolean()
    row_475 = fields.Boolean()
    row_476 = fields.Boolean()
    row_477 = fields.Boolean()
    row_478 = fields.Boolean()
    row_479 = fields.Boolean()
    row_480 = fields.Boolean()
    row_481 = fields.Boolean()
    row_482 = fields.Boolean()
    row_483 = fields.Boolean()
    row_484 = fields.Boolean()
    row_485 = fields.Boolean()
    row_486 = fields.Boolean()
    row_487 = fields.Boolean()
    row_488 = fields.Boolean()
    row_489 = fields.Boolean()
    row_490 = fields.Boolean()
    row_491 = fields.Boolean()
    row_492 = fields.Boolean()
    row_493 = fields.Boolean()
    row_494 = fields.Boolean()
    row_495 = fields.Boolean()
    row_496 = fields.Boolean()
    row_497 = fields.Boolean()
    row_498 = fields.Boolean()
    row_499 = fields.Boolean()
    row_500 = fields.Boolean()
    
    is_duplicated = fields.Boolean(string="Duplicated")
    bom_lines = fields.One2many('consolidate.bom.line', 'worksheet_id', string="BOM",copy=False)        
    fabric_bom_lines = fields.One2many('consolidate.bom.line', 'worksheet_id', string="Fabric",domain=[('is_fabric_product', '=', True)])        
    accessories_bom_lines = fields.One2many('consolidate.bom.line', 'worksheet_id', string="Accessories",domain=[('is_accessories_product', '=', True)])        
    thread_bom_lines = fields.One2many('consolidate.bom.line', 'worksheet_id', string="Thread",domain=[('is_thread_product', '=', True)])        
    packing_material_bom_lines = fields.One2many('consolidate.bom.line', 'worksheet_id', string="Thread",domain=[('is_packing_material_product', '=', True)])
    
    # Cost line fields referenced in code
    ch_chargers_line_ids = fields.One2many('consolidate.bom.charger.line', 'worksheet_id', string="Charger Lines")
    other_cost_line_ids = fields.One2many('consolidate.bom.other.cost.line', 'worksheet_id', string="Other Cost Lines")
    other_process_cost_line_ids = fields.One2many('consolidate.bom.process.cost.line', 'worksheet_id', string="Process Cost Lines")
    make_cost_temp_id = fields.Many2one('make.cost.template', string="Make Cost Template")        

    def action_amend_bom(self):
        """Create amendment button functionality"""
        if not self.bom_lines:
            raise UserError(_('Please create worksheet before making amendments.'))
        
        # Capture current state before amendment
        current_data = self._capture_current_state()
        
        # Create amendment record
        amendment = self.env['consolidate.bom.amendment'].create({
            'worksheet_id': self.id,
            'amendment_number': self.amendment_count + 1,
            'amendment_date': fields.Datetime.now(),
            'user_id': self.env.user.id,
            'old_data': json.dumps(current_data),
            'state': 'draft'
        })
        
        # Update amendment count
        self.write({
            'amendment_count': self.amendment_count + 1,
            'is_amended': True
        })
        
        # Make worksheet editable by changing state to draft if needed
        if self.state != 'draft':
            self.write({'state': 'draft'})
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Amendment Created'),
                'message': _('Amendment #%s has been created. You can now make changes to the worksheet.') % amendment.amendment_number,
                'type': 'success',
                'sticky': False,
            }
        }

    def _capture_current_state(self):
        """Capture current state of BOM lines for amendment tracking"""
        current_data = {
            'bom_lines': [],
            'basic_info': {
                'finished_product_id': self.finished_product_id.id,
                'routing_id': self.routing_id.id,
                'quantity': self.quantity,
                'variant_count': self.variant_count
            }
        }
        
        # Capture BOM line data efficiently
        for line in self.bom_lines:
            line_data = {
                'id': line.id,
                'col_product_id': line.col_product_id.id if line.col_product_id else False,
                'is_fabric_product': line.is_fabric_product,
                'is_accessories_product': line.is_accessories_product,
                'is_thread_product': line.is_thread_product,
                'is_packing_material_product': line.is_packing_material_product,
                'bom_operation_id': line.bom_operation_id.id if line.bom_operation_id else False,
                'variant_quantiy_501': line.variant_quantiy_501,
                'variants': {}
            }
            
            # Capture only non-zero variant quantities for efficiency
            for i in range(1, 501):
                field_name = f'variant_quantiy_{i}'
                if hasattr(line, field_name):
                    value = getattr(line, field_name)
                    if value and value != '0.00':
                        line_data['variants'][field_name] = value
            
            current_data['bom_lines'].append(line_data)
        
        return current_data

    def action_save_amendment(self):
        """Save amendment changes and capture differences"""
        if not self.is_amended:
            raise UserError(_('No active amendment found.'))
        
        # Get the latest amendment
        latest_amendment = self.amendment_history_ids.filtered(lambda x: x.state == 'draft').sorted('amendment_number', reverse=True)[:1]
        
        if not latest_amendment:
            raise UserError(_('No draft amendment found.'))
        
        # Capture new state
        new_data = self._capture_current_state()
        old_data = json.loads(latest_amendment.old_data)
        
        # Calculate differences
        changes = self._calculate_changes(old_data, new_data)
        
        # Update amendment with new data and changes
        latest_amendment.write({
            'new_data': json.dumps(new_data),
            'changes_summary': json.dumps(changes),
            'state': 'confirmed'
        })
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Amendment Saved'),
                'message': _('Amendment #%s has been saved successfully.') % latest_amendment.amendment_number,
                'type': 'success',
                'sticky': False,
            }
        }

    def _calculate_changes(self, old_data, new_data):
        """Calculate differences between old and new data"""
        changes = {
            'basic_info_changes': {},
            'line_changes': {
                'added': [],
                'modified': [],
                'deleted': []
            }
        }
        
        # Check basic info changes
        old_basic = old_data.get('basic_info', {})
        new_basic = new_data.get('basic_info', {})
        
        for key in ['finished_product_id', 'routing_id', 'quantity', 'variant_count']:
            if old_basic.get(key) != new_basic.get(key):
                changes['basic_info_changes'][key] = {
                    'old': old_basic.get(key),
                    'new': new_basic.get(key)
                }
        
        # Create lookup dictionaries for efficient comparison
        old_lines = {line['id']: line for line in old_data.get('bom_lines', [])}
        new_lines = {line['id']: line for line in new_data.get('bom_lines', [])}
        
        # Find deleted lines
        for line_id in old_lines:
            if line_id not in new_lines:
                changes['line_changes']['deleted'].append(old_lines[line_id])
        
        # Find added and modified lines
        for line_id, new_line in new_lines.items():
            if line_id not in old_lines:
                changes['line_changes']['added'].append(new_line)
            else:
                old_line = old_lines[line_id]
                line_changes = self._compare_line_data(old_line, new_line)
                if line_changes:
                    changes['line_changes']['modified'].append({
                        'line_id': line_id,
                        'product_name': self.env['product.product'].browse(new_line['col_product_id']).name if new_line['col_product_id'] else '',
                        'changes': line_changes
                    })
        
        return changes

    def _compare_line_data(self, old_line, new_line):
        """Compare individual line data and return changes"""
        changes = {}
        
        # Compare basic fields
        basic_fields = ['col_product_id', 'is_fabric_product', 'is_accessories_product', 
                       'is_thread_product', 'is_packing_material_product', 'bom_operation_id', 'variant_quantiy_501']
        
        for field in basic_fields:
            if old_line.get(field) != new_line.get(field):
                changes[field] = {
                    'old': old_line.get(field),
                    'new': new_line.get(field)
                }
        
        # Compare variant quantities
        old_variants = old_line.get('variants', {})
        new_variants = new_line.get('variants', {})
        
        # Get all variant fields that have changed
        all_variant_fields = set(old_variants.keys()) | set(new_variants.keys())
        variant_changes = {}
        
        for field in all_variant_fields:
            old_val = old_variants.get(field, '0.00')
            new_val = new_variants.get(field, '0.00')
            if old_val != new_val:
                variant_changes[field] = {
                    'old': old_val,
                    'new': new_val
                }
        
        if variant_changes:
            changes['variants'] = variant_changes
        
        return changes

    @api.ondelete(at_uninstall=False)
    def _not_unlink_if_bom_created(self):
        """
        Prevent the deletion of a Master
        """
        if self.bom_ids:
            raise UserError(_("The Record cannot be Deleted because it is linked with Bill of Materials."))

    # To do ;- Copy Button is not hiding in action so, validation was added
    @api.returns('self', lambda value: value.id)
    def copy(self, default=None):
        res = super(ConsolidateBom,self).copy(default)
        if res:
            raise UserError(_("Due to restrictions, the record cannot be duplicated!"))
        return res


class ConsolidateBomAmendment(models.Model):
    _name = "consolidate.bom.amendment"
    _description = 'Consolidated BOM Amendment History'
    _order = 'amendment_number desc'

    worksheet_id = fields.Many2one('consolidate.bom.worksheet', string="Worksheet", required=True, ondelete='cascade')
    amendment_number = fields.Integer(string="Amendment #", required=True)
    amendment_date = fields.Datetime(string="Amendment Date", required=True)
    user_id = fields.Many2one('res.users', string="Amended By", required=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed')
    ], string='State', default='draft')
    
    old_data = fields.Text(string="Old Data")  # JSON string
    new_data = fields.Text(string="New Data")  # JSON string
    changes_summary = fields.Text(string="Changes Summary")  # JSON string
    
    name = fields.Char(string="Name", compute="_compute_name", store=True)
    
    @api.depends('worksheet_id', 'amendment_number')
    def _compute_name(self):
        for record in self:
            if record.worksheet_id and record.amendment_number:
                record.name = f"Amendment #{record.amendment_number} - {record.worksheet_id.finished_product_id.name}"
            else:
                record.name = "Amendment"

    def action_view_changes(self):
        """Open a wizard to view detailed changes"""
        return {
            'name': _('Amendment Changes'),
            'type': 'ir.actions.act_window',
            'view_mode': 'form',
            'res_model': 'consolidate.bom.amendment.wizard',
            'context': {
                'default_amendment_id': self.id,
            },
            'target': 'new'
        }


class ConsolidateBomAmendmentWizard(models.TransientModel):
    _name = "consolidate.bom.amendment.wizard"
    _description = 'Amendment Changes Wizard'

    amendment_id = fields.Many2one('consolidate.bom.amendment', string="Amendment", required=True)
    changes_html = fields.Html(string="Changes", compute="_compute_changes_html")

    @api.depends('amendment_id')
    def _compute_changes_html(self):
        for record in self:
            if record.amendment_id and record.amendment_id.changes_summary:
                changes = json.loads(record.amendment_id.changes_summary)
                html = self._generate_changes_html(changes)
                record.changes_html = html
            else:
                record.changes_html = "<p>No changes found.</p>"

    def _generate_changes_html(self, changes):
        """Generate HTML representation of changes"""
        html = "<div class='amendment-changes'>"
        
        # Basic info changes
        if changes.get('basic_info_changes'):
            html += "<h3>Basic Information Changes:</h3><ul>"
            for field, change in changes['basic_info_changes'].items():
                field_label = field.replace('_', ' ').title()
                html += f"<li><strong>{field_label}:</strong> {change['old']} → {change['new']}</li>"
            html += "</ul>"
        
        # Line changes
        line_changes = changes.get('line_changes', {})
        
        if line_changes.get('added'):
            html += f"<h3>Added Lines ({len(line_changes['added'])}):</h3><ul>"
            for line in line_changes['added']:
                product_name = self.env['product.product'].browse(line['col_product_id']).name if line['col_product_id'] else 'Unknown Product'
                html += f"<li>{product_name}</li>"
            html += "</ul>"
        
        if line_changes.get('deleted'):
            html += f"<h3>Deleted Lines ({len(line_changes['deleted'])}):</h3><ul>"
            for line in line_changes['deleted']:
                product_name = self.env['product.product'].browse(line['col_product_id']).name if line['col_product_id'] else 'Unknown Product'
                html += f"<li>{product_name}</li>"
            html += "</ul>"
        
        if line_changes.get('modified'):
            html += f"<h3>Modified Lines ({len(line_changes['modified'])}):</h3>"
            for line in line_changes['modified']:
                html += f"<h4>{line['product_name']}:</h4><ul>"
                for field, change in line['changes'].items():
                    if field == 'variants':
                        html += "<li><strong>Variant Quantities:</strong><ul>"
                        for variant_field, variant_change in change.items():
                            variant_num = variant_field.split('_')[-1]
                            html += f"<li>Variant {variant_num}: {variant_change['old']} → {variant_change['new']}</li>"
                        html += "</ul></li>"
                    else:
                        field_label = field.replace('_', ' ').title()
                        html += f"<li><strong>{field_label}:</strong> {change['old']} → {change['new']}</li>"
                html += "</ul>"
        
        html += "</div>"
        return html


    def view_bom_list(self):
        bom_view = self.env.ref('p7_consolidated_bom.mrp_bom_tree_view_bom')
        return {
            "type": "ir.actions.act_window",
            "res_model": "mrp.bom",
            "view_id": bom_view.id,
            'views': [(bom_view.id, 'tree'), (False, 'form')],
            'view_mode': 'tree, form',
            "context": {"create": False},
            "domain": [('id', 'in', self.bom_ids.ids)],
            "name": "BOM",
        }

    def action_create_bom(self):
        if self.bom_lines:
            self.action_create_bom_master()

            # if self.row_product_id_1:
            message_id = self.env['messages.wizard'].create(
                {'message': _("BOM has been Created/ Updated Successfully.")})

            return {
                'name': _('Success'),
                'type': 'ir.actions.act_window',
                'view_mode': 'form',
                'res_model': 'messages.wizard',
                'res_id': message_id.id,
                'target': 'new'
            }

        else:
            raise UserError(_('Please create & fill Worksheet before generating BOM.'))

    def action_create_bom_master(self):
        if self.routing_id:
            operation_lines = []
            for o in self.routing_id.operation_lines:
                o_line_val = (0, 0, {'name': o.operation_id.name, 'workcenter_id': o.workcenter_id.id, 'time_cycle': 15,
                                     'sequence': 1}),
                operation_lines.append(o_line_val)

        # we fetch product variants list from first line
        # and columns which is not 0 will be appended to cols_with_vals
        # for each item in cols_with_vals we will create seperate bom
        products_dict = {}
        cols_with_vals = {}
        variant_line = self.bom_lines.filtered(lambda x: x.is_first_line)
        for i in range(1,501):
            val = f'variant_quantiy_{i}'
            products_dict[val]=variant_line[val]
        for rec in self.bom_lines.filtered(lambda x: not x.is_first_line):
            for i in range(1,501):
                val = f'variant_quantiy_{i}'
                if rec[val] != '0.00' and rec[val] != False:
                    cols_with_vals[val]=rec[val]
        fg_product = self.finished_product_id.product_variant_ids     
        for i,j in cols_with_vals.items():
            product_tmpl_id = self.finished_product_id.id
            split_i = str(i).split('_')
            if split_i and split_i[-1].isdigit():
                index = int(split_i[-1]) - 1
                # Check if the index is within the valid range
                if 0 <= index < len(fg_product):
                    product = fg_product[index]
            # product = fg_product[int(str(i).split('_')[-1])-1]
            product_uom_id = product.uom_id.id
            product_qty = self.quantity
            product_ids = products_dict[i]
            bom_lines,make_cost_lines,other_cost_lines,other_process_cost_lines = [],[],[],[]
            for item in self.bom_lines.filtered(lambda x: not x.is_first_line):
                # To check if product category has parent category  otherwise it assing categ_id
                if item.col_product_id.categ_id.parent_id:
                    categ_id = item.col_product_id.categ_id.parent_id.id
                else:
                    categ_id = item.col_product_id.categ_id.id
                
                
                if item[i] != '0.00':
                    wastage_value = float(item[i]) * (float(item.variant_quantiy_501) / 100)
                    # Have to round by adding 0.5 to round up
                    # wastage_round_up = math.floor(wastage_value + 0.5)
                    line_val = (0, 0, {'product_id': item.col_product_id.id,'categ_id': categ_id,'product_qty': item[i], 'temp_operation_id':item.bom_operation_id.id,
                                       'is_fabric_product':item.is_fabric_product, 'fabric_product_id': item.cols_product_id.id,
                                       'is_accessories_product':item.is_accessories_product, 'accessories_product_id': item.cols_accessories_product_id.id,
                                       'is_thread_product':item.is_thread_product, 'thread_product_id': item.cols_thread_product_id.id,
                                       'is_packing_material_product':item.is_packing_material_product, 'packing_material_product_id': item.cols_packing_material_product_id.id,'cost_wastage':item.variant_quantiy_501,'wastage':"%.02f" % wastage_value
                                       })
                    bom_lines.append(line_val)
            for item_make_cost in self.ch_chargers_line_ids:
                make_cost_line_val = (0, 0, {'product_tmp_id': item_make_cost.product_tmplated_id.id,
                                             'duration_min': item_make_cost.duration_minute,
                                             'time_efficiency': item_make_cost.time_efficiency,
                                             'cost_per_minute': item_make_cost.cost_per_minute,
                                             'total_treatment_cost': item_make_cost.total_treatment_cost
                                             })

                make_cost_lines.append(make_cost_line_val)

            for item_other_cost in self.other_cost_line_ids:
                make_cost_line_val = (0, 0, {'product_id': item_other_cost.product_id.id,
                                             'amount_type': item_other_cost.amount_type,
                                             'amount': item_other_cost.amount,
                                             'percentage': item_other_cost.percentage,
                                             'sequence': item_other_cost.sequence
                                             })

                other_cost_lines.append(make_cost_line_val)

            for item_process_other_cost in self.other_process_cost_line_ids:
                make_cost_line_val = (0, 0, {'operation_name_id': item_process_other_cost.operation_name_id.id, 'components_id': item_process_other_cost.operation_name_id.id,
                                             'percentage_other_process_costing': item_process_other_cost.percentage_other_process_costing
                                             })

                other_process_cost_lines.append(make_cost_line_val)

            self.create_bom_value(bom_lines, make_cost_lines, other_cost_lines, other_process_cost_lines, product.id,
                                  product_tmpl_id, product_uom_id, product_qty, product_ids)

    def create_bom_value(self, bom_lines, make_cost_lines,  other_cost_lines, other_process_cost_lines, product_id, product_tmpl_id, product_uom_id, product_qty, product_ids):

        bom = self.env['mrp.bom'].search(
            [('product_id', '=', product_id), ('consolidated_bom_id', '=', self.id)], limit=1)

        if bom:
            bom.bom_line_ids = [(5, 0, 0)]
            bom.operation_ids = [(5, 0, 0)]
            bom.treatment_cost_line.unlink()
            bom.other_costing_line.unlink()
            bom.other_process_cost_line.unlink()
            bom.write({'bom_line_ids': bom_lines, 'treatment_cost_line': make_cost_lines,
                       'other_costing_line': other_cost_lines,
                       'other_process_cost_line': other_process_cost_lines,
                       'make_cost_temp_id': self.make_cost_temp_id.id
                       })
        else:
            bom = self.env['mrp.bom'].create({
                'consolidated_bom_id': self.id,
                'code': product_ids,
                'product_id': product_id,
                'product_tmpl_id': product_tmpl_id,
                'product_uom_id': product_uom_id,
                'consumption': 'flexible',
                'product_qty': product_qty,
                'type': 'normal',
                'bom_line_ids': bom_lines,
                'treatment_cost_line': make_cost_lines,
                'other_costing_line': other_cost_lines,
                'other_process_cost_line': other_process_cost_lines,
                'make_cost_temp_id': self.make_cost_temp_id.id
            })

            self.write({'bom_ids': [(4, bom.id, 0)], })
        operation_lines = []
        for o in self.routing_id.operation_lines:
            operations = self.env['mrp.routing.workcenter'].create({
                'operation_name_id': o.operation_name_id.id,'name':o.operation_name_id.name,
                'workcenter_id': o.workcenter_id.id, 'bom_id': bom.id, 'time_cycle_manual': o.time_cycle_manage,
            })
            if bom:
                get_same_id =  bom.bom_line_ids.filtered(lambda l: l.temp_operation_id.id == o.operation_name_id.id)
                if get_same_id: 
                    get_same_id.operation_id = operations.id
                   

    def action_clear_worksheet(self):
        self.create_done = False
        self.bom_lines =[(5, 0, 0)]
        self.row_1= self.row_2=self.row_3=self.row_4=self.row_5=self.row_6=self.row_7=self.row_8=self.row_9=self.row_10=False
        self.row_11=self.row_12=self.row_13=self.row_14=self.row_15=self.row_16=self.row_17=self.row_18=self.row_19=self.row_20=False
        self.row_21=self.row_22=self.row_23=self.row_24=self.row_25=self.row_26=self.row_27=self.row_28=self.row_29=self.row_30=False
        self.row_31=self.row_32=self.row_33=self.row_34=self.row_35=self.row_36=self.row_37=self.row_38=self.row_39=self.row_40=False
        self.row_41=self.row_42=self.row_43=self.row_44=self.row_45=self.row_46=self.row_47=self.row_48=self.row_49=self.row_50=False
        self.row_51=self.row_52=self.row_53=self.row_54=self.row_55=self.row_56=self.row_57=self.row_58=self.row_59=self.row_60=False
        self.row_61=self.row_62=self.row_63=self.row_64=self.row_65=self.row_66=self.row_67=self.row_68=self.row_69=self.row_70=False
        self.row_71=self.row_72=self.row_73=self.row_74=self.row_75=self.row_76=self.row_77=self.row_78=self.row_79=self.row_80=False
        self.row_81=self.row_82=self.row_83=self.row_84=self.row_85=self.row_86=self.row_87=self.row_88=self.row_89=self.row_90=False
        self.row_91=self.row_92=self.row_93=self.row_94=self.row_95=self.row_96=self.row_97=self.row_98=self.row_99=self.row_100=False
        self.row_101 =self.row_102 =self.row_103 =self.row_104 =self.row_105 =self.row_106 =self.row_107 =self.row_108 =self.row_109 =self.row_110 = False
        self.row_111 =self.row_112 =self.row_113 =self.row_114 =self.row_115 =self.row_116 =self.row_117 =self.row_118 =self.row_119 =self.row_120 = False
        self.row_121 =self.row_122 =self.row_123 =self.row_124 =self.row_125 =self.row_126 =self.row_127 =self.row_128 =self.row_129 =self.row_130 = False
        self.row_131 =self.row_132 =self.row_133 =self.row_134 =self.row_135 =self.row_136 =self.row_137 =self.row_138 =self.row_139 =self.row_140 = False
        self.row_141 =self.row_142 =self.row_143 =self.row_144 =self.row_145 =self.row_146 =self.row_147 =self.row_148 =self.row_149 =self.row_150 = False
        self.row_151 =self.row_152 =self.row_153 =self.row_154 =self.row_155 =self.row_156 =self.row_157 =self.row_158 =self.row_159 =self.row_160 = False
        self.row_161 =self.row_162 =self.row_163 =self.row_164 =self.row_165 =self.row_166 =self.row_167 =self.row_168 =self.row_169 =self.row_170 = False
        self.row_171 =self.row_172 =self.row_173 =self.row_174 =self.row_175 =self.row_176 =self.row_177 =self.row_178 =self.row_179 =self.row_180 = False
        self.row_181 =self.row_182 =self.row_183 =self.row_184 =self.row_185 =self.row_186 =self.row_187 =self.row_188 =self.row_189 =self.row_190 = False
        self.row_191 =self.row_192 =self.row_193 =self.row_194 =self.row_195 =self.row_196 =self.row_197 =self.row_198 =self.row_199 =self.row_200 = False
        self.row_201 =self.row_202 =self.row_203 =self.row_204 =self.row_205 =self.row_206 =self.row_207 =self.row_208 =self.row_209 =self.row_210 = False
        self.row_211 =self.row_212 =self.row_213 =self.row_214 =self.row_215 =self.row_216 =self.row_217 =self.row_218 =self.row_219 =self.row_220 = False
        self.row_221 =self.row_222 =self.row_223 =self.row_224 =self.row_225 =self.row_226 =self.row_227 =self.row_228 =self.row_229 =self.row_230 = False
        self.row_231 =self.row_232 =self.row_233 =self.row_234 =self.row_235 =self.row_236 =self.row_237 =self.row_238 =self.row_239 =self.row_240 = False
        self.row_241 =self.row_242 =self.row_243 =self.row_244 =self.row_245 =self.row_246 =self.row_247 =self.row_248 =self.row_249 =self.row_250 = False
        self.row_251 =self.row_252 =self.row_253 =self.row_254 =self.row_255 =self.row_256 =self.row_257 =self.row_258 =self.row_259 =self.row_260 = False
        self.row_261 =self.row_262 =self.row_263 =self.row_264 =self.row_265 =self.row_266 =self.row_267 =self.row_268 =self.row_269 =self.row_270 = False
        self.row_271 =self.row_272 =self.row_273 =self.row_274 =self.row_275 =self.row_276 =self.row_277 =self.row_278 =self.row_279 =self.row_280 = False
        self.row_281 =self.row_282 =self.row_283 =self.row_284 =self.row_285 =self.row_286 =self.row_287 =self.row_288 =self.row_289 =self.row_290 = False
        self.row_291 =self.row_292 =self.row_293 =self.row_294 =self.row_295 =self.row_296 =self.row_297 =self.row_298 =self.row_299 =self.row_300 = False

        self.row_301 =self.row_302 =self.row_303 =self.row_304 =self.row_305 =self.row_306 =self.row_307 =self.row_308 =self.row_309 =self.row_310 = False
        self.row_311 =self.row_312 =self.row_313 =self.row_314 =self.row_315 =self.row_316 =self.row_317 =self.row_318 =self.row_319 =self.row_320 = False
        self.row_321 =self.row_322 =self.row_323 =self.row_324 =self.row_325 =self.row_326 =self.row_327 =self.row_328 =self.row_329 =self.row_330 = False
        self.row_331 =self.row_332 =self.row_333 =self.row_334 =self.row_335 =self.row_336 =self.row_337 =self.row_338 =self.row_339 =self.row_340 = False
        self.row_341 =self.row_342 =self.row_343 =self.row_344 =self.row_345 =self.row_346 =self.row_347 =self.row_348 =self.row_349 =self.row_350 = False
        self.row_351 =self.row_352 =self.row_353 =self.row_354 =self.row_355 =self.row_356 =self.row_357 =self.row_358 =self.row_359 =self.row_360 = False
        self.row_361 =self.row_362 =self.row_363 =self.row_364 =self.row_365 =self.row_366 =self.row_367 =self.row_368 =self.row_369 =self.row_370 = False
        self.row_371 =self.row_372 =self.row_373 =self.row_374 =self.row_375 =self.row_376 =self.row_377 =self.row_378 =self.row_379 =self.row_380 = False
        self.row_381 =self.row_382 =self.row_383 =self.row_384 =self.row_385 =self.row_386 =self.row_387 =self.row_388 =self.row_389 =self.row_390 = False
        self.row_391 =self.row_392 =self.row_393 =self.row_394 =self.row_395 =self.row_396 =self.row_397 =self.row_398 =self.row_399 =self.row_400 = False

        self.row_401 =self.row_402 =self.row_403 =self.row_404 =self.row_405 =self.row_406 =self.row_407 =self.row_408 =self.row_409 =self.row_410 = False
        self.row_411 =self.row_412 =self.row_413 =self.row_414 =self.row_415 =self.row_416 =self.row_417 =self.row_418 =self.row_419 =self.row_420 = False
        self.row_421 =self.row_422 =self.row_423 =self.row_424 =self.row_425 =self.row_426 =self.row_427 =self.row_428 =self.row_429 =self.row_430 = False
        self.row_431 =self.row_432 =self.row_433 =self.row_434 =self.row_435 =self.row_436 =self.row_437 =self.row_438 =self.row_439 =self.row_440 = False
        self.row_441 =self.row_442 =self.row_443 =self.row_444 =self.row_445 =self.row_446 =self.row_447 =self.row_448 =self.row_449 =self.row_450 = False
        self.row_451 =self.row_452 =self.row_453 =self.row_454 =self.row_455 =self.row_456 =self.row_457 =self.row_458 =self.row_459 =self.row_460 = False
        self.row_461 =self.row_462 =self.row_463 =self.row_464 =self.row_465 =self.row_466 =self.row_467 =self.row_468 =self.row_469 =self.row_470 = False
        self.row_471 =self.row_472 =self.row_473 =self.row_474 =self.row_475 =self.row_476 =self.row_477 =self.row_478 =self.row_479 =self.row_480 = False
        self.row_481 =self.row_482 =self.row_483 =self.row_484 =self.row_485 =self.row_486 =self.row_487 =self.row_488 =self.row_489 =self.row_490 = False
        self.row_491 =self.row_492 =self.row_493 =self.row_494 =self.row_495 =self.row_496 =self.row_497 =self.row_498 =self.row_499 =self.row_500 = False

        
    def action_create_worksheet(self):
        # To fetch Fabric realted product catergories and assign a many2many field for using domain in product under fabric tab
        base_fabric_ids = self.env['product.category'].search([('name','=','Fabric')], limit=1).id        
        base_fabric_insulation_ids = self.env['product.category'].search([('name','=','Insulation')]).ids    
        base_fabric_interlining_ids = self.env['product.category'].search([('name','=','Interlining'),('parent_id','!=',base_fabric_ids)]).ids        
        
        fabric_category_child_ids = self.env['product.category'].search(['|','|',('name','=','Fabric'),('id','=',base_fabric_interlining_ids),('id','=',base_fabric_insulation_ids)])        
        self.fabric_category_ids = fabric_category_child_ids
        
        # To fetch accessories realted product catergories and assign a many2many field for using domain in product under accessories tab
        base_accessories_ids = self.env['product.category'].search([('name','=','Accessories')], limit=1).id        
        accessories_category_child_ids = self.env['product.category'].search(['|',('parent_id','=',base_accessories_ids),('name','=','Accessories')])        
        self.accessories_category_ids = accessories_category_child_ids
        
        # To fetch thread realted product catergories and assign a many2many field for using domain in product under thread tab
        base_thread_ids = self.env['product.category'].search([('name','=','Thread')], limit=1).id        
        thread_category_child_ids = self.env['product.category'].search(['|',('parent_id','=',base_thread_ids),('name','=','Thread')])        
        self.thread_category_ids = thread_category_child_ids
        
        # To fetch packing_material realted product catergories and assign a many2many field for using domain in product under packing_material tab
        base_packing_material_ids = self.env['product.category'].search([('name','=','Packing Material')], limit=1).id        
        packing_material_category_child_ids = self.env['product.category'].search(['|',('parent_id','=',base_packing_material_ids),('name','=','Packing Material')])        
        self.packing_material_category_ids = packing_material_category_child_ids
        
        
        self.consumption_operation_ids = self.routing_id.operation_lines.mapped('operation_name_id')
        
        fg_product = self.finished_product_id.product_variant_ids
        if len(fg_product) > 500:
            raise UserError('Unable to create worksheet, Selected product has more than 500 variants!')
        self.variant_count = len(fg_product)
        consolidate_bom_worksheet = self.env['consolidate.bom.worksheet'].search([('id','=',self.id)])
        

        if self.env.context.get('create_bom'):
            # self.action_clear_worksheet()
            self.create_done = True

            consolidate_bom_line = self.env['consolidate.bom.line'].create({
                'worksheet_id': self.id,
                'is_first_line': True,
                'is_thread_product':True,
                'is_packing_material_product':True,
                'is_fabric_product':True,
                'is_accessories_product':True,
                })
            inc = 1
            for rec in fg_product:
                line_val = f'variant_quantiy_{inc}'
                worksheet_val = f'row_{inc}'
                consolidate_bom_line[line_val] = rec.product_template_attribute_value_ids._get_combination_name()
                consolidate_bom_worksheet[worksheet_val] = True
                inc += 1
            for i in range(inc,501):
                worksheet_val = f'row_{inc}'
                consolidate_bom_worksheet[worksheet_val] = False
                        
        else:
            first_line = self.bom_lines.filtered(lambda l: l.is_first_line)
            inc = 1
            for rec in fg_product:
                line_val = f'variant_quantiy_{inc}'
                worksheet_val = f'row_{inc}'
                first_line[line_val] = rec.product_template_attribute_value_ids._get_combination_name()
                consolidate_bom_worksheet[worksheet_val] = True
                inc += 1
            for i in range(inc,501):
                worksheet_val = f'row_{i}'
                consolidate_bom_worksheet[worksheet_val] = False

    def action_copy_bom(self):
        return {
            'name': _('Copy BOM'),
            'type': 'ir.actions.act_window',
            'view_mode': 'form',
            'res_model': 'consolidate.copy.bom',
            'context': {
                'active_model': 'consolidate.bom.worksheet',
                'active_id': self.id,
                'default_consolidate_bom_id': self.id,
            },
            'target': 'new'
        }


class ConsolidateBomLine(models.Model):
    _name = "consolidate.bom.line"

    worksheet_id = fields.Many2one('consolidate.bom.worksheet')
    is_first_line = fields.Boolean()
    is_fabric_product = fields.Boolean(string='Is Fabric Product')
    is_accessories_product = fields.Boolean(string='Is Accessoried Product')
    is_thread_product = fields.Boolean(string='Is Thread Product')
    is_packing_material_product = fields.Boolean(string='Is Packing Material Product')
    bom_operation_id = fields.Many2one("operation.name.master", string="Consumed in Operation")


    col_product_id = fields.Many2one('product.product', string="Product")
    variant_quantiy_501 = fields.Char(string="Wastage",default="0.0")
    cols_product_id = fields.Many2one('product.product', string="Product")
    cols_accessories_product_id = fields.Many2one('product.product', string="Product")
    cols_thread_product_id = fields.Many2one('product.product', string="Product")
    cols_packing_material_product_id = fields.Many2one('product.product', string="Product")
    #  All the below fields starts with "variant_row" and "row_product_id" can be commented or removed on next deployment#
    ######################################################################################################################
    row_product_id_1 = fields.Many2one('product.product', string="Variant 1")
    row_product_id_2 = fields.Many2one('product.product', string="Variant 2")
    row_product_id_3 = fields.Many2one('product.product', string="Variant 3")
    row_product_id_4 = fields.Many2one('product.product', string="Variant 4")
    row_product_id_5 = fields.Many2one('product.product', string="Variant 5")
    row_product_id_6 = fields.Many2one('product.product', string="Variant 6")
    row_product_id_7 = fields.Many2one('product.product', string="Variant 7")
    row_product_id_8 = fields.Many2one('product.product', string="Variant 8")
    row_product_id_9 = fields.Many2one('product.product', string="Variant 9")
    row_product_id_10 = fields.Many2one('product.product', string="Variant 10")

    row_product_id_11 = fields.Many2one('product.product', string="Variant 11")
    row_product_id_12 = fields.Many2one('product.product', string="Variant 12")
    row_product_id_13 = fields.Many2one('product.product', string="Variant 13")
    row_product_id_14 = fields.Many2one('product.product', string="Variant 14")
    row_product_id_15 = fields.Many2one('product.product', string="Variant 15")
    row_product_id_16 = fields.Many2one('product.product', string="Variant 16")
    row_product_id_17 = fields.Many2one('product.product', string="Variant 17")
    row_product_id_18 = fields.Many2one('product.product', string="Variant 18")
    row_product_id_19 = fields.Many2one('product.product', string="Variant 19")
    row_product_id_20 = fields.Many2one('product.product', string="Variant 20")

    row_product_id_21 = fields.Many2one('product.product', string="Variant 21")
    row_product_id_22 = fields.Many2one('product.product', string="Variant 22")
    row_product_id_23 = fields.Many2one('product.product', string="Variant 23")
    row_product_id_24 = fields.Many2one('product.product', string="Variant 24")
    row_product_id_25 = fields.Many2one('product.product', string="Variant 25")
    row_product_id_26 = fields.Many2one('product.product', string="Variant 26")
    row_product_id_27 = fields.Many2one('product.product', string="Variant 27")
    row_product_id_28 = fields.Many2one('product.product', string="Variant 28")
    row_product_id_29 = fields.Many2one('product.product', string="Variant 29")
    row_product_id_30 = fields.Many2one('product.product', string="Variant 30")

    row_product_id_31 = fields.Many2one('product.product', string="Variant 31")
    row_product_id_32 = fields.Many2one('product.product', string="Variant 32")
    row_product_id_33 = fields.Many2one('product.product', string="Variant 33")
    row_product_id_34 = fields.Many2one('product.product', string="Variant 34")
    row_product_id_35 = fields.Many2one('product.product', string="Variant 35")
    row_product_id_36 = fields.Many2one('product.product', string="Variant 36")
    row_product_id_37 = fields.Many2one('product.product', string="Variant 37")
    row_product_id_38 = fields.Many2one('product.product', string="Variant 38")
    row_product_id_39 = fields.Many2one('product.product', string="Variant 39")
    row_product_id_40 = fields.Many2one('product.product', string="Variant 40")
    row_product_id_41 = fields.Many2one('product.product', string="Variant 41")
    row_product_id_42 = fields.Many2one('product.product', string="Variant 42")
    row_product_id_43 = fields.Many2one('product.product', string="Variant 43")
    row_product_id_44 = fields.Many2one('product.product', string="Variant 44")
    row_product_id_45 = fields.Many2one('product.product', string="Variant 45")
    row_product_id_46 = fields.Many2one('product.product', string="Variant 46")
    row_product_id_47 = fields.Many2one('product.product', string="Variant 47")
    row_product_id_48 = fields.Many2one('product.product', string="Variant 48")
    row_product_id_49 = fields.Many2one('product.product', string="Variant 49")
    row_product_id_50 = fields.Many2one('product.product', string="Variant 50")

    row_quantity_1 = fields.Float(string="Consumption Qty")
    row_quantity_2 = fields.Float(string="Consumption Qty")
    row_quantity_3 = fields.Float(string="Consumption Qty")
    row_quantity_4 = fields.Float(string="Consumption Qty")
    row_quantity_5 = fields.Float(string="Consumption Qty")
    row_quantity_6 = fields.Float(string="Consumption Qty")
    row_quantity_7 = fields.Float(string="Consumption Qty")
    row_quantity_8 = fields.Float(string="Consumption Qty")
    row_quantity_9 = fields.Float(string="Consumption Qty")
    row_quantity_10 = fields.Float(string="Consumption Qty")
    row_quantity_11 = fields.Float(string="Consumption Qty")
    row_quantity_12 = fields.Float(string="Consumption Qty")
    row_quantity_13 = fields.Float(string="Consumption Qty")
    row_quantity_14 = fields.Float(string="Consumption Qty")
    row_quantity_15 = fields.Float(string="Consumption Qty")
    row_quantity_16 = fields.Float(string="Consumption Qty")
    row_quantity_17 = fields.Float(string="Consumption Qty")
    row_quantity_18 = fields.Float(string="Consumption Qty")
    row_quantity_19 = fields.Float(string="Consumption Qty")
    row_quantity_20 = fields.Float(string="Consumption Qty")
    row_quantity_21 = fields.Float(string="Consumption Qty")
    row_quantity_22 = fields.Float(string="Consumption Qty")
    row_quantity_23 = fields.Float(string="Consumption Qty")
    row_quantity_24 = fields.Float(string="Consumption Qty")
    row_quantity_25 = fields.Float(string="Consumption Qty")
    row_quantity_26 = fields.Float(string="Consumption Qty")
    row_quantity_27 = fields.Float(string="Consumption Qty")
    row_quantity_28 = fields.Float(string="Consumption Qty")
    row_quantity_29 = fields.Float(string="Consumption Qty")
    row_quantity_30 = fields.Float(string="Consumption Qty")

    row_quantity_31 = fields.Float(string="Consumption Qty")
    row_quantity_32 = fields.Float(string="Consumption Qty")
    row_quantity_33 = fields.Float(string="Consumption Qty")
    row_quantity_34 = fields.Float(string="Consumption Qty")
    row_quantity_35 = fields.Float(string="Consumption Qty")
    row_quantity_36 = fields.Float(string="Consumption Qty")
    row_quantity_37 = fields.Float(string="Consumption Qty")
    row_quantity_38 = fields.Float(string="Consumption Qty")
    row_quantity_39 = fields.Float(string="Consumption Qty")
    row_quantity_40 = fields.Float(string="Consumption Qty")
    row_quantity_41 = fields.Float(string="Consumption Qty")
    row_quantity_42 = fields.Float(string="Consumption Qty")
    row_quantity_43 = fields.Float(string="Consumption Qty")
    row_quantity_44 = fields.Float(string="Consumption Qty")
    row_quantity_45 = fields.Float(string="Consumption Qty")
    row_quantity_46 = fields.Float(string="Consumption Qty")
    row_quantity_47 = fields.Float(string="Consumption Qty")
    row_quantity_48 = fields.Float(string="Consumption Qty")
    row_quantity_49 = fields.Float(string="Consumption Qty")
    row_quantity_50 = fields.Float(string="Consumption Qty")

    variant_row_1 = fields.Char(string="Variant")
    variant_row_2 = fields.Char(string="Variant")
    variant_row_3 = fields.Char(string="Variant")
    variant_row_4 = fields.Char(string="Variant")
    variant_row_5 = fields.Char(string="Variant")
    variant_row_6 = fields.Char(string="Variant")
    variant_row_7 = fields.Char(string="Variant")
    variant_row_8 = fields.Char(string="Variant")
    variant_row_9 = fields.Char(string="Variant")
    variant_row_10 = fields.Char(string="Variant")
    variant_row_11 = fields.Char(string="Variant")
    variant_row_12 = fields.Char(string="Variant")
    variant_row_13 = fields.Char(string="Variant")
    variant_row_14 = fields.Char(string="Variant")
    variant_row_15 = fields.Char(string="Variant")
    variant_row_16 = fields.Char(string="Variant")
    variant_row_17 = fields.Char(string="Variant")
    variant_row_18 = fields.Char(string="Variant")
    variant_row_19 = fields.Char(string="Variant")
    variant_row_20 = fields.Char(string="Variant")
    variant_row_21 = fields.Char(string="Variant")
    variant_row_22 = fields.Char(string="Variant")
    variant_row_23 = fields.Char(string="Variant")
    variant_row_24 = fields.Char(string="Variant")
    variant_row_25 = fields.Char(string="Variant")
    variant_row_26 = fields.Char(string="Variant")
    variant_row_27 = fields.Char(string="Variant")
    variant_row_28 = fields.Char(string="Variant")
    variant_row_29 = fields.Char(string="Variant")
    variant_row_30 = fields.Char(string="Variant")

    variant_row_31 = fields.Char(string="Variant")
    variant_row_32 = fields.Char(string="Variant")
    variant_row_33 = fields.Char(string="Variant")
    variant_row_34 = fields.Char(string="Variant")
    variant_row_35 = fields.Char(string="Variant")
    variant_row_36 = fields.Char(string="Variant")
    variant_row_37 = fields.Char(string="Variant")
    variant_row_38 = fields.Char(string="Variant")
    variant_row_39 = fields.Char(string="Variant")
    variant_row_40 = fields.Char(string="Variant")
    variant_row_41 = fields.Char(string="Variant")
    variant_row_42 = fields.Char(string="Variant")
    variant_row_43 = fields.Char(string="Variant")
    variant_row_44 = fields.Char(string="Variant")
    variant_row_45 = fields.Char(string="Variant")
    variant_row_46 = fields.Char(string="Variant")
    variant_row_47 = fields.Char(string="Variant")
    variant_row_48 = fields.Char(string="Variant")
    variant_row_49 = fields.Char(string="Variant")
    variant_row_50 = fields.Char(string="Variant")
    ###########################################################################################################
    ###########################################################################################################
    variant_quantiy_1 = fields.Char()
    variant_quantiy_2 = fields.Char()
    variant_quantiy_3 = fields.Char()
    variant_quantiy_4 = fields.Char()
    variant_quantiy_5 = fields.Char()
    variant_quantiy_6 = fields.Char()
    variant_quantiy_7 = fields.Char()
    variant_quantiy_8 = fields.Char()
    variant_quantiy_9 = fields.Char()
    variant_quantiy_10 = fields.Char()
    variant_quantiy_11 = fields.Char()
    variant_quantiy_12 = fields.Char()
    variant_quantiy_13 = fields.Char()
    variant_quantiy_14 = fields.Char()
    variant_quantiy_15 = fields.Char()
    variant_quantiy_16 = fields.Char()
    variant_quantiy_17 = fields.Char()
    variant_quantiy_18 = fields.Char()
    variant_quantiy_19 = fields.Char()
    variant_quantiy_20 = fields.Char()
    variant_quantiy_21 = fields.Char()
    variant_quantiy_22 = fields.Char()
    variant_quantiy_23 = fields.Char()
    variant_quantiy_24 = fields.Char()
    variant_quantiy_25 = fields.Char()
    variant_quantiy_26 = fields.Char()
    variant_quantiy_27 = fields.Char()
    variant_quantiy_28 = fields.Char()
    variant_quantiy_29 = fields.Char()
    variant_quantiy_30 = fields.Char()
    variant_quantiy_31 = fields.Char()
    variant_quantiy_32 = fields.Char()
    variant_quantiy_33 = fields.Char()
    variant_quantiy_34 = fields.Char()
    variant_quantiy_35 = fields.Char()
    variant_quantiy_36 = fields.Char()
    variant_quantiy_37 = fields.Char()
    variant_quantiy_38 = fields.Char()
    variant_quantiy_39 = fields.Char()
    variant_quantiy_40 = fields.Char()
    variant_quantiy_41 = fields.Char()
    variant_quantiy_42 = fields.Char()
    variant_quantiy_43 = fields.Char()
    variant_quantiy_44 = fields.Char()
    variant_quantiy_45 = fields.Char()
    variant_quantiy_46 = fields.Char()
    variant_quantiy_47 = fields.Char()
    variant_quantiy_48 = fields.Char()
    variant_quantiy_49 = fields.Char()
    variant_quantiy_50 = fields.Char()
    variant_quantiy_51 = fields.Char()
    variant_quantiy_52 = fields.Char()
    variant_quantiy_53 = fields.Char()
    variant_quantiy_54 = fields.Char()
    variant_quantiy_55 = fields.Char()
    variant_quantiy_56 = fields.Char()
    variant_quantiy_57 = fields.Char()
    variant_quantiy_58 = fields.Char()
    variant_quantiy_59 = fields.Char()
    variant_quantiy_60 = fields.Char()
    variant_quantiy_61 = fields.Char()
    variant_quantiy_62 = fields.Char()
    variant_quantiy_63 = fields.Char()
    variant_quantiy_64 = fields.Char()
    variant_quantiy_65 = fields.Char()
    variant_quantiy_66 = fields.Char()
    variant_quantiy_67 = fields.Char()
    variant_quantiy_68 = fields.Char()
    variant_quantiy_69 = fields.Char()
    variant_quantiy_70 = fields.Char()
    variant_quantiy_71 = fields.Char()
    variant_quantiy_72 = fields.Char()
    variant_quantiy_73 = fields.Char()
    variant_quantiy_74 = fields.Char()
    variant_quantiy_75 = fields.Char()
    variant_quantiy_76 = fields.Char()
    variant_quantiy_77 = fields.Char()
    variant_quantiy_78 = fields.Char()
    variant_quantiy_79 = fields.Char()
    variant_quantiy_80 = fields.Char()
    variant_quantiy_81 = fields.Char()
    variant_quantiy_82 = fields.Char()
    variant_quantiy_83 = fields.Char()
    variant_quantiy_84 = fields.Char()
    variant_quantiy_85 = fields.Char()
    variant_quantiy_86 = fields.Char()
    variant_quantiy_87 = fields.Char()
    variant_quantiy_88 = fields.Char()
    variant_quantiy_89 = fields.Char()
    variant_quantiy_90 = fields.Char()
    variant_quantiy_91 = fields.Char()
    variant_quantiy_92 = fields.Char()
    variant_quantiy_93 = fields.Char()
    variant_quantiy_94 = fields.Char()
    variant_quantiy_95 = fields.Char()
    variant_quantiy_96 = fields.Char()
    variant_quantiy_97 = fields.Char()
    variant_quantiy_98 = fields.Char()
    variant_quantiy_99 = fields.Char()
    variant_quantiy_100 = fields.Char()
    variant_quantiy_101 = fields.Char()
    variant_quantiy_102 = fields.Char()
    variant_quantiy_103 = fields.Char()
    variant_quantiy_104 = fields.Char()
    variant_quantiy_105 = fields.Char()
    variant_quantiy_106 = fields.Char()
    variant_quantiy_107 = fields.Char()
    variant_quantiy_108 = fields.Char()
    variant_quantiy_109 = fields.Char()
    variant_quantiy_110 = fields.Char()
    variant_quantiy_111 = fields.Char()
    variant_quantiy_112 = fields.Char()
    variant_quantiy_113 = fields.Char()
    variant_quantiy_114 = fields.Char()
    variant_quantiy_115 = fields.Char()
    variant_quantiy_116 = fields.Char()
    variant_quantiy_117 = fields.Char()
    variant_quantiy_118 = fields.Char()
    variant_quantiy_119 = fields.Char()
    variant_quantiy_120 = fields.Char()
    variant_quantiy_121 = fields.Char()
    variant_quantiy_122 = fields.Char()
    variant_quantiy_123 = fields.Char()
    variant_quantiy_124 = fields.Char()
    variant_quantiy_125 = fields.Char()
    variant_quantiy_126 = fields.Char()
    variant_quantiy_127 = fields.Char()
    variant_quantiy_128 = fields.Char()
    variant_quantiy_129 = fields.Char()
    variant_quantiy_130 = fields.Char()
    variant_quantiy_131 = fields.Char()
    variant_quantiy_132 = fields.Char()
    variant_quantiy_133 = fields.Char()
    variant_quantiy_134 = fields.Char()
    variant_quantiy_135 = fields.Char()
    variant_quantiy_136 = fields.Char()
    variant_quantiy_137 = fields.Char()
    variant_quantiy_138 = fields.Char()
    variant_quantiy_139 = fields.Char()
    variant_quantiy_140 = fields.Char()
    variant_quantiy_141 = fields.Char()
    variant_quantiy_142 = fields.Char()
    variant_quantiy_143 = fields.Char()
    variant_quantiy_144 = fields.Char()
    variant_quantiy_145 = fields.Char()
    variant_quantiy_146 = fields.Char()
    variant_quantiy_147 = fields.Char()
    variant_quantiy_148 = fields.Char()
    variant_quantiy_149 = fields.Char()
    variant_quantiy_150 = fields.Char()
    variant_quantiy_151 = fields.Char()
    variant_quantiy_152 = fields.Char()
    variant_quantiy_153 = fields.Char()
    variant_quantiy_154 = fields.Char()
    variant_quantiy_155 = fields.Char()
    variant_quantiy_156 = fields.Char()
    variant_quantiy_157 = fields.Char()
    variant_quantiy_158 = fields.Char()
    variant_quantiy_159 = fields.Char()
    variant_quantiy_160 = fields.Char()
    variant_quantiy_161 = fields.Char()
    variant_quantiy_162 = fields.Char()
    variant_quantiy_163 = fields.Char()
    variant_quantiy_164 = fields.Char()
    variant_quantiy_165 = fields.Char()
    variant_quantiy_166 = fields.Char()
    variant_quantiy_167 = fields.Char()
    variant_quantiy_168 = fields.Char()
    variant_quantiy_169 = fields.Char()
    variant_quantiy_170 = fields.Char()
    variant_quantiy_171 = fields.Char()
    variant_quantiy_172 = fields.Char()
    variant_quantiy_173 = fields.Char()
    variant_quantiy_174 = fields.Char()
    variant_quantiy_175 = fields.Char()
    variant_quantiy_176 = fields.Char()
    variant_quantiy_177 = fields.Char()
    variant_quantiy_178 = fields.Char()
    variant_quantiy_179 = fields.Char()
    variant_quantiy_180 = fields.Char()
    variant_quantiy_181 = fields.Char()
    variant_quantiy_182 = fields.Char()
    variant_quantiy_183 = fields.Char()
    variant_quantiy_184 = fields.Char()
    variant_quantiy_185 = fields.Char()
    variant_quantiy_186 = fields.Char()
    variant_quantiy_187 = fields.Char()
    variant_quantiy_188 = fields.Char()
    variant_quantiy_189 = fields.Char()
    variant_quantiy_190 = fields.Char()
    variant_quantiy_191 = fields.Char()
    variant_quantiy_192 = fields.Char()
    variant_quantiy_193 = fields.Char()
    variant_quantiy_194 = fields.Char()
    variant_quantiy_195 = fields.Char()
    variant_quantiy_196 = fields.Char()
    variant_quantiy_197 = fields.Char()
    variant_quantiy_198 = fields.Char()
    variant_quantiy_199 = fields.Char()
    variant_quantiy_200 = fields.Char()
    variant_quantiy_201 = fields.Char()
    variant_quantiy_202 = fields.Char()
    variant_quantiy_203 = fields.Char()
    variant_quantiy_204 = fields.Char()
    variant_quantiy_205 = fields.Char()
    variant_quantiy_206 = fields.Char()
    variant_quantiy_207 = fields.Char()
    variant_quantiy_208 = fields.Char()
    variant_quantiy_209 = fields.Char()
    variant_quantiy_210 = fields.Char()
    variant_quantiy_211 = fields.Char()
    variant_quantiy_212 = fields.Char()
    variant_quantiy_213 = fields.Char()
    variant_quantiy_214 = fields.Char()
    variant_quantiy_215 = fields.Char()
    variant_quantiy_216 = fields.Char()
    variant_quantiy_217 = fields.Char()
    variant_quantiy_218 = fields.Char()
    variant_quantiy_219 = fields.Char()
    variant_quantiy_220 = fields.Char()
    variant_quantiy_221 = fields.Char()
    variant_quantiy_222 = fields.Char()
    variant_quantiy_223 = fields.Char()
    variant_quantiy_224 = fields.Char()
    variant_quantiy_225 = fields.Char()
    variant_quantiy_226 = fields.Char()
    variant_quantiy_227 = fields.Char()
    variant_quantiy_228 = fields.Char()
    variant_quantiy_229 = fields.Char()
    variant_quantiy_230 = fields.Char()
    variant_quantiy_231 = fields.Char()
    variant_quantiy_232 = fields.Char()
    variant_quantiy_233 = fields.Char()
    variant_quantiy_234 = fields.Char()
    variant_quantiy_235 = fields.Char()
    variant_quantiy_236 = fields.Char()
    variant_quantiy_237 = fields.Char()
    variant_quantiy_238 = fields.Char()
    variant_quantiy_239 = fields.Char()
    variant_quantiy_240 = fields.Char()
    variant_quantiy_241 = fields.Char()
    variant_quantiy_242 = fields.Char()
    variant_quantiy_243 = fields.Char()
    variant_quantiy_244 = fields.Char()
    variant_quantiy_245 = fields.Char()
    variant_quantiy_246 = fields.Char()
    variant_quantiy_247 = fields.Char()
    variant_quantiy_248 = fields.Char()
    variant_quantiy_249 = fields.Char()
    variant_quantiy_250 = fields.Char()
    variant_quantiy_251 = fields.Char()
    variant_quantiy_252 = fields.Char()
    variant_quantiy_253 = fields.Char()
    variant_quantiy_254 = fields.Char()
    variant_quantiy_255 = fields.Char()
    variant_quantiy_256 = fields.Char()
    variant_quantiy_257 = fields.Char()
    variant_quantiy_258 = fields.Char()
    variant_quantiy_259 = fields.Char()
    variant_quantiy_260 = fields.Char()
    variant_quantiy_261 = fields.Char()
    variant_quantiy_262 = fields.Char()
    variant_quantiy_263 = fields.Char()
    variant_quantiy_264 = fields.Char()
    variant_quantiy_265 = fields.Char()
    variant_quantiy_266 = fields.Char()
    variant_quantiy_267 = fields.Char()
    variant_quantiy_268 = fields.Char()
    variant_quantiy_269 = fields.Char()
    variant_quantiy_270 = fields.Char()
    variant_quantiy_271 = fields.Char()
    variant_quantiy_272 = fields.Char()
    variant_quantiy_273 = fields.Char()
    variant_quantiy_274 = fields.Char()
    variant_quantiy_275 = fields.Char()
    variant_quantiy_276 = fields.Char()
    variant_quantiy_277 = fields.Char()
    variant_quantiy_278 = fields.Char()
    variant_quantiy_279 = fields.Char()
    variant_quantiy_280 = fields.Char()
    variant_quantiy_281 = fields.Char()
    variant_quantiy_282 = fields.Char()
    variant_quantiy_283 = fields.Char()
    variant_quantiy_284 = fields.Char()
    variant_quantiy_285 = fields.Char()
    variant_quantiy_286 = fields.Char()
    variant_quantiy_287 = fields.Char()
    variant_quantiy_288 = fields.Char()
    variant_quantiy_289 = fields.Char()
    variant_quantiy_290 = fields.Char()
    variant_quantiy_291 = fields.Char()
    variant_quantiy_292 = fields.Char()
    variant_quantiy_293 = fields.Char()
    variant_quantiy_294 = fields.Char()
    variant_quantiy_295 = fields.Char()
    variant_quantiy_296 = fields.Char()
    variant_quantiy_297 = fields.Char()
    variant_quantiy_298 = fields.Char()
    variant_quantiy_299 = fields.Char()
    variant_quantiy_300 = fields.Char()
    variant_quantiy_301 = fields.Char()

    variant_quantiy_302 = fields.Char()
    variant_quantiy_303 = fields.Char()
    variant_quantiy_304 = fields.Char()
    variant_quantiy_305 = fields.Char()
    variant_quantiy_306 = fields.Char()
    variant_quantiy_307 = fields.Char()
    variant_quantiy_308 = fields.Char()
    variant_quantiy_309 = fields.Char()
    variant_quantiy_310 = fields.Char()
    variant_quantiy_311 = fields.Char()
    variant_quantiy_312 = fields.Char()
    variant_quantiy_313 = fields.Char()
    variant_quantiy_314 = fields.Char()
    variant_quantiy_315 = fields.Char()
    variant_quantiy_316 = fields.Char()
    variant_quantiy_317 = fields.Char()
    variant_quantiy_318 = fields.Char()
    variant_quantiy_319 = fields.Char()
    variant_quantiy_320 = fields.Char()
    variant_quantiy_321 = fields.Char()
    variant_quantiy_322 = fields.Char()
    variant_quantiy_323 = fields.Char()
    variant_quantiy_324 = fields.Char()
    variant_quantiy_325 = fields.Char()
    variant_quantiy_326 = fields.Char()
    variant_quantiy_327 = fields.Char()
    variant_quantiy_328 = fields.Char()
    variant_quantiy_329 = fields.Char()
    variant_quantiy_330 = fields.Char()
    variant_quantiy_331 = fields.Char()
    variant_quantiy_332 = fields.Char()
    variant_quantiy_333 = fields.Char()
    variant_quantiy_334 = fields.Char()
    variant_quantiy_335 = fields.Char()
    variant_quantiy_336 = fields.Char()
    variant_quantiy_337 = fields.Char()
    variant_quantiy_338 = fields.Char()
    variant_quantiy_339 = fields.Char()
    variant_quantiy_340 = fields.Char()
    variant_quantiy_341 = fields.Char()
    variant_quantiy_342 = fields.Char()
    variant_quantiy_343 = fields.Char()
    variant_quantiy_344 = fields.Char()
    variant_quantiy_345 = fields.Char()
    variant_quantiy_346 = fields.Char()
    variant_quantiy_347 = fields.Char()
    variant_quantiy_348 = fields.Char()
    variant_quantiy_349 = fields.Char()
    variant_quantiy_350 = fields.Char()
    variant_quantiy_351 = fields.Char()
    variant_quantiy_352 = fields.Char()
    variant_quantiy_353 = fields.Char()
    variant_quantiy_354 = fields.Char()
    variant_quantiy_355 = fields.Char()
    variant_quantiy_356 = fields.Char()
    variant_quantiy_357 = fields.Char()
    variant_quantiy_358 = fields.Char()
    variant_quantiy_359 = fields.Char()
    variant_quantiy_360 = fields.Char()
    variant_quantiy_361 = fields.Char()
    variant_quantiy_362 = fields.Char()
    variant_quantiy_363 = fields.Char()
    variant_quantiy_364 = fields.Char()
    variant_quantiy_365 = fields.Char()
    variant_quantiy_366 = fields.Char()
    variant_quantiy_367 = fields.Char()
    variant_quantiy_368 = fields.Char()
    variant_quantiy_369 = fields.Char()
    variant_quantiy_370 = fields.Char()
    variant_quantiy_371 = fields.Char()
    variant_quantiy_372 = fields.Char()
    variant_quantiy_373 = fields.Char()
    variant_quantiy_374 = fields.Char()
    variant_quantiy_375 = fields.Char()
    variant_quantiy_376 = fields.Char()
    variant_quantiy_377 = fields.Char()
    variant_quantiy_378 = fields.Char()
    variant_quantiy_379 = fields.Char()
    variant_quantiy_380 = fields.Char()
    variant_quantiy_381 = fields.Char()
    variant_quantiy_382 = fields.Char()
    variant_quantiy_383 = fields.Char()
    variant_quantiy_384 = fields.Char()
    variant_quantiy_385 = fields.Char()
    variant_quantiy_386 = fields.Char()
    variant_quantiy_387 = fields.Char()
    variant_quantiy_388 = fields.Char()
    variant_quantiy_389 = fields.Char()
    variant_quantiy_390 = fields.Char()
    variant_quantiy_391 = fields.Char()
    variant_quantiy_392 = fields.Char()
    variant_quantiy_393 = fields.Char()
    variant_quantiy_394 = fields.Char()
    variant_quantiy_395 = fields.Char()
    variant_quantiy_396 = fields.Char()
    variant_quantiy_397 = fields.Char()
    variant_quantiy_398 = fields.Char()
    variant_quantiy_399 = fields.Char()
    variant_quantiy_400 = fields.Char()

    variant_quantiy_401 = fields.Char()
    variant_quantiy_402 = fields.Char()
    variant_quantiy_403 = fields.Char()
    variant_quantiy_404 = fields.Char()
    variant_quantiy_405 = fields.Char()
    variant_quantiy_406 = fields.Char()
    variant_quantiy_407 = fields.Char()
    variant_quantiy_408 = fields.Char()
    variant_quantiy_409 = fields.Char()
    variant_quantiy_410 = fields.Char()
    variant_quantiy_411 = fields.Char()
    variant_quantiy_412 = fields.Char()
    variant_quantiy_413 = fields.Char()
    variant_quantiy_414 = fields.Char()
    variant_quantiy_415 = fields.Char()
    variant_quantiy_416 = fields.Char()
    variant_quantiy_417 = fields.Char()
    variant_quantiy_418 = fields.Char()
    variant_quantiy_419 = fields.Char()
    variant_quantiy_420 = fields.Char()
    variant_quantiy_421 = fields.Char()
    variant_quantiy_422 = fields.Char()
    variant_quantiy_423 = fields.Char()
    variant_quantiy_424 = fields.Char()
    variant_quantiy_425 = fields.Char()
    variant_quantiy_426 = fields.Char()
    variant_quantiy_427 = fields.Char()
    variant_quantiy_428 = fields.Char()
    variant_quantiy_429 = fields.Char()
    variant_quantiy_430 = fields.Char()
    variant_quantiy_431 = fields.Char()
    variant_quantiy_432 = fields.Char()
    variant_quantiy_433 = fields.Char()
    variant_quantiy_434 = fields.Char()
    variant_quantiy_435 = fields.Char()
    variant_quantiy_436 = fields.Char()
    variant_quantiy_437 = fields.Char()
    variant_quantiy_438 = fields.Char()
    variant_quantiy_439 = fields.Char()
    variant_quantiy_440 = fields.Char()
    variant_quantiy_441 = fields.Char()
    variant_quantiy_442 = fields.Char()
    variant_quantiy_443 = fields.Char()
    variant_quantiy_444 = fields.Char()
    variant_quantiy_445 = fields.Char()
    variant_quantiy_446 = fields.Char()
    variant_quantiy_447 = fields.Char()
    variant_quantiy_448 = fields.Char()
    variant_quantiy_449 = fields.Char()
    variant_quantiy_450 = fields.Char()
    variant_quantiy_451 = fields.Char()
    variant_quantiy_452 = fields.Char()
    variant_quantiy_453 = fields.Char()
    variant_quantiy_454 = fields.Char()
    variant_quantiy_455 = fields.Char()
    variant_quantiy_456 = fields.Char()
    variant_quantiy_457 = fields.Char()
    variant_quantiy_458 = fields.Char()
    variant_quantiy_459 = fields.Char()
    variant_quantiy_460 = fields.Char()
    variant_quantiy_461 = fields.Char()
    variant_quantiy_462 = fields.Char()
    variant_quantiy_463 = fields.Char()
    variant_quantiy_464 = fields.Char()
    variant_quantiy_465 = fields.Char()
    variant_quantiy_466 = fields.Char()
    variant_quantiy_467 = fields.Char()
    variant_quantiy_468 = fields.Char()
    variant_quantiy_469 = fields.Char()
    variant_quantiy_470 = fields.Char()
    variant_quantiy_471 = fields.Char()
    variant_quantiy_472 = fields.Char()
    variant_quantiy_473 = fields.Char()
    variant_quantiy_474 = fields.Char()
    variant_quantiy_475 = fields.Char()
    variant_quantiy_476 = fields.Char()
    variant_quantiy_477 = fields.Char()
    variant_quantiy_478 = fields.Char()
    variant_quantiy_479 = fields.Char()
    variant_quantiy_480 = fields.Char()
    variant_quantiy_481 = fields.Char()
    variant_quantiy_482 = fields.Char()
    variant_quantiy_483 = fields.Char()
    variant_quantiy_484 = fields.Char()
    variant_quantiy_485 = fields.Char()
    variant_quantiy_486 = fields.Char()
    variant_quantiy_487 = fields.Char()
    variant_quantiy_488 = fields.Char()
    variant_quantiy_489 = fields.Char()
    variant_quantiy_490 = fields.Char()
    variant_quantiy_491 = fields.Char()
    variant_quantiy_492 = fields.Char()
    variant_quantiy_493 = fields.Char()
    variant_quantiy_494 = fields.Char()
    variant_quantiy_495 = fields.Char()
    variant_quantiy_496 = fields.Char()
    variant_quantiy_497 = fields.Char()
    variant_quantiy_498 = fields.Char()
    variant_quantiy_499 = fields.Char()
    variant_quantiy_500 = fields.Char()


    @api.onchange('variant_quantiy_1','variant_quantiy_2','variant_quantiy_3','variant_quantiy_4','variant_quantiy_5','variant_quantiy_6','variant_quantiy_7','variant_quantiy_8','variant_quantiy_9','variant_quantiy_10',
                  'variant_quantiy_11','variant_quantiy_12','variant_quantiy_13','variant_quantiy_14','variant_quantiy_15','variant_quantiy_16','variant_quantiy_17','variant_quantiy_18','variant_quantiy_19','variant_quantiy_20',
                  'variant_quantiy_21','variant_quantiy_22','variant_quantiy_23','variant_quantiy_24','variant_quantiy_25','variant_quantiy_26','variant_quantiy_27','variant_quantiy_28','variant_quantiy_29','variant_quantiy_30',
                  'variant_quantiy_31','variant_quantiy_32','variant_quantiy_33','variant_quantiy_34','variant_quantiy_35','variant_quantiy_36','variant_quantiy_37','variant_quantiy_38','variant_quantiy_39','variant_quantiy_40',
                  'variant_quantiy_41','variant_quantiy_42','variant_quantiy_43','variant_quantiy_44','variant_quantiy_45','variant_quantiy_46','variant_quantiy_47','variant_quantiy_48','variant_quantiy_49','variant_quantiy_50',
                  'variant_quantiy_51','variant_quantiy_52','variant_quantiy_53','variant_quantiy_54','variant_quantiy_55','variant_quantiy_56','variant_quantiy_57','variant_quantiy_58','variant_quantiy_59','variant_quantiy_60',
                  'variant_quantiy_61','variant_quantiy_62','variant_quantiy_63','variant_quantiy_64','variant_quantiy_65','variant_quantiy_66','variant_quantiy_67','variant_quantiy_68','variant_quantiy_69','variant_quantiy_70',
                  'variant_quantiy_71','variant_quantiy_72','variant_quantiy_73','variant_quantiy_74','variant_quantiy_75','variant_quantiy_76','variant_quantiy_77','variant_quantiy_78','variant_quantiy_79','variant_quantiy_80',
                  'variant_quantiy_81','variant_quantiy_82','variant_quantiy_83','variant_quantiy_84','variant_quantiy_85','variant_quantiy_86','variant_quantiy_87','variant_quantiy_88','variant_quantiy_89','variant_quantiy_90',
                  'variant_quantiy_91','variant_quantiy_92','variant_quantiy_93','variant_quantiy_94','variant_quantiy_95','variant_quantiy_96','variant_quantiy_97','variant_quantiy_98','variant_quantiy_99','variant_quantiy_100',
                  'variant_quantiy_101','variant_quantiy_102','variant_quantiy_103','variant_quantiy_104','variant_quantiy_105','variant_quantiy_106','variant_quantiy_107','variant_quantiy_108','variant_quantiy_109','variant_quantiy_110',
                  'variant_quantiy_111','variant_quantiy_112','variant_quantiy_113','variant_quantiy_114','variant_quantiy_115','variant_quantiy_116','variant_quantiy_117','variant_quantiy_118','variant_quantiy_119','variant_quantiy_120',
                  'variant_quantiy_121','variant_quantiy_122','variant_quantiy_123','variant_quantiy_124','variant_quantiy_125','variant_quantiy_126','variant_quantiy_127','variant_quantiy_128','variant_quantiy_129','variant_quantiy_130',
                  'variant_quantiy_131','variant_quantiy_132','variant_quantiy_133','variant_quantiy_134','variant_quantiy_135','variant_quantiy_136','variant_quantiy_137','variant_quantiy_138','variant_quantiy_139','variant_quantiy_140',
                  'variant_quantiy_141','variant_quantiy_142','variant_quantiy_143','variant_quantiy_144','variant_quantiy_145','variant_quantiy_146','variant_quantiy_147','variant_quantiy_148','variant_quantiy_149','variant_quantiy_150',
                  'variant_quantiy_151','variant_quantiy_152','variant_quantiy_153','variant_quantiy_154','variant_quantiy_155','variant_quantiy_156','variant_quantiy_157','variant_quantiy_158','variant_quantiy_159','variant_quantiy_160',
                    'variant_quantiy_161','variant_quantiy_162','variant_quantiy_163','variant_quantiy_164','variant_quantiy_165','variant_quantiy_166','variant_quantiy_167','variant_quantiy_168','variant_quantiy_169','variant_quantiy_170',
                    'variant_quantiy_171','variant_quantiy_172','variant_quantiy_173','variant_quantiy_174','variant_quantiy_175','variant_quantiy_176','variant_quantiy_177','variant_quantiy_178','variant_quantiy_179','variant_quantiy_180',
                    'variant_quantiy_181','variant_quantiy_182','variant_quantiy_183','variant_quantiy_184','variant_quantiy_185','variant_quantiy_186','variant_quantiy_187','variant_quantiy_188','variant_quantiy_189','variant_quantiy_190',
                    'variant_quantiy_191','variant_quantiy_192','variant_quantiy_193','variant_quantiy_194','variant_quantiy_195','variant_quantiy_196','variant_quantiy_197','variant_quantiy_198','variant_quantiy_199','variant_quantiy_200',
                    'variant_quantiy_201','variant_quantiy_202','variant_quantiy_203','variant_quantiy_204','variant_quantiy_205','variant_quantiy_206','variant_quantiy_207','variant_quantiy_208','variant_quantiy_209','variant_quantiy_210',
                    'variant_quantiy_211','variant_quantiy_212','variant_quantiy_213','variant_quantiy_214','variant_quantiy_215','variant_quantiy_216','variant_quantiy_217','variant_quantiy_218','variant_quantiy_219','variant_quantiy_220',
                    'variant_quantiy_221','variant_quantiy_222','variant_quantiy_223','variant_quantiy_224','variant_quantiy_225','variant_quantiy_226','variant_quantiy_227','variant_quantiy_228','variant_quantiy_229','variant_quantiy_230',
                    'variant_quantiy_231','variant_quantiy_232','variant_quantiy_233','variant_quantiy_234','variant_quantiy_235','variant_quantiy_236','variant_quantiy_237','variant_quantiy_238','variant_quantiy_239','variant_quantiy_240',
                    'variant_quantiy_241','variant_quantiy_242','variant_quantiy_243','variant_quantiy_244','variant_quantiy_245','variant_quantiy_246','variant_quantiy_247','variant_quantiy_248','variant_quantiy_249','variant_quantiy_250',
                    'variant_quantiy_251','variant_quantiy_252','variant_quantiy_253','variant_quantiy_254','variant_quantiy_255','variant_quantiy_256','variant_quantiy_257','variant_quantiy_258','variant_quantiy_259','variant_quantiy_260',
                    'variant_quantiy_261','variant_quantiy_262','variant_quantiy_263','variant_quantiy_264','variant_quantiy_265','variant_quantiy_266','variant_quantiy_267','variant_quantiy_268','variant_quantiy_269','variant_quantiy_270',
                    'variant_quantiy_271','variant_quantiy_272','variant_quantiy_273','variant_quantiy_274','variant_quantiy_275','variant_quantiy_276','variant_quantiy_277','variant_quantiy_278','variant_quantiy_279','variant_quantiy_280',
                    'variant_quantiy_281','variant_quantiy_282','variant_quantiy_283','variant_quantiy_284','variant_quantiy_285','variant_quantiy_286','variant_quantiy_287','variant_quantiy_288','variant_quantiy_289','variant_quantiy_290',
                    'variant_quantiy_291','variant_quantiy_292','variant_quantiy_293','variant_quantiy_294','variant_quantiy_295','variant_quantiy_296','variant_quantiy_297','variant_quantiy_298','variant_quantiy_299','variant_quantiy_300',
                    'variant_quantiy_301','variant_quantiy_302','variant_quantiy_303','variant_quantiy_304','variant_quantiy_305','variant_quantiy_306','variant_quantiy_307','variant_quantiy_308','variant_quantiy_309','variant_quantiy_310',
                    'variant_quantiy_311','variant_quantiy_312','variant_quantiy_313','variant_quantiy_314','variant_quantiy_315','variant_quantiy_316','variant_quantiy_317','variant_quantiy_318','variant_quantiy_319','variant_quantiy_320',
                    'variant_quantiy_321','variant_quantiy_322','variant_quantiy_323','variant_quantiy_324','variant_quantiy_325','variant_quantiy_326','variant_quantiy_327','variant_quantiy_328','variant_quantiy_329','variant_quantiy_330',
                    'variant_quantiy_331','variant_quantiy_332','variant_quantiy_333','variant_quantiy_334','variant_quantiy_335','variant_quantiy_336','variant_quantiy_337','variant_quantiy_338','variant_quantiy_339','variant_quantiy_340',
                    'variant_quantiy_341','variant_quantiy_342','variant_quantiy_343','variant_quantiy_344','variant_quantiy_345','variant_quantiy_346','variant_quantiy_347','variant_quantiy_348','variant_quantiy_349','variant_quantiy_350',
                    'variant_quantiy_351','variant_quantiy_352','variant_quantiy_353','variant_quantiy_354','variant_quantiy_355','variant_quantiy_356','variant_quantiy_357','variant_quantiy_358','variant_quantiy_359','variant_quantiy_360',
                    'variant_quantiy_361','variant_quantiy_362','variant_quantiy_363','variant_quantiy_364','variant_quantiy_365','variant_quantiy_366','variant_quantiy_367','variant_quantiy_368','variant_quantiy_369','variant_quantiy_370',
                    'variant_quantiy_371','variant_quantiy_372','variant_quantiy_373','variant_quantiy_374','variant_quantiy_375','variant_quantiy_376','variant_quantiy_377','variant_quantiy_378','variant_quantiy_379','variant_quantiy_380',
                    'variant_quantiy_381','variant_quantiy_382','variant_quantiy_383','variant_quantiy_384','variant_quantiy_385','variant_quantiy_386','variant_quantiy_387','variant_quantiy_388','variant_quantiy_389','variant_quantiy_390',
                    'variant_quantiy_391','variant_quantiy_392','variant_quantiy_393','variant_quantiy_394','variant_quantiy_395','variant_quantiy_396','variant_quantiy_397','variant_quantiy_398','variant_quantiy_399','variant_quantiy_400',
                    
                    'variant_quantiy_401','variant_quantiy_402','variant_quantiy_403','variant_quantiy_404','variant_quantiy_405','variant_quantiy_406','variant_quantiy_407','variant_quantiy_408','variant_quantiy_409','variant_quantiy_410',
                    'variant_quantiy_411','variant_quantiy_412','variant_quantiy_413','variant_quantiy_414','variant_quantiy_415','variant_quantiy_416','variant_quantiy_417','variant_quantiy_418','variant_quantiy_419','variant_quantiy_420',
                    'variant_quantiy_421','variant_quantiy_422','variant_quantiy_423','variant_quantiy_424','variant_quantiy_425','variant_quantiy_426','variant_quantiy_427','variant_quantiy_428','variant_quantiy_429','variant_quantiy_430',
                    'variant_quantiy_431','variant_quantiy_432','variant_quantiy_433','variant_quantiy_434','variant_quantiy_435','variant_quantiy_436','variant_quantiy_437','variant_quantiy_438','variant_quantiy_439','variant_quantiy_440',
                    'variant_quantiy_441','variant_quantiy_442','variant_quantiy_443','variant_quantiy_444','variant_quantiy_445','variant_quantiy_446','variant_quantiy_447','variant_quantiy_448','variant_quantiy_449','variant_quantiy_450',
                    'variant_quantiy_451','variant_quantiy_452','variant_quantiy_453','variant_quantiy_454','variant_quantiy_455','variant_quantiy_456','variant_quantiy_457','variant_quantiy_458','variant_quantiy_459','variant_quantiy_460',
                    'variant_quantiy_461','variant_quantiy_462','variant_quantiy_463','variant_quantiy_464','variant_quantiy_465','variant_quantiy_466','variant_quantiy_467','variant_quantiy_468','variant_quantiy_469','variant_quantiy_470',
                    'variant_quantiy_471','variant_quantiy_472','variant_quantiy_473','variant_quantiy_474','variant_quantiy_475','variant_quantiy_476','variant_quantiy_477','variant_quantiy_478','variant_quantiy_479','variant_quantiy_480',
                    'variant_quantiy_481','variant_quantiy_482','variant_quantiy_483','variant_quantiy_484','variant_quantiy_485','variant_quantiy_486','variant_quantiy_487','variant_quantiy_488','variant_quantiy_489','variant_quantiy_490',
                    'variant_quantiy_491','variant_quantiy_492','variant_quantiy_493','variant_quantiy_494','variant_quantiy_495','variant_quantiy_496','variant_quantiy_497','variant_quantiy_498','variant_quantiy_499','variant_quantiy_500',)
    def onchange_quantity(self):
        # will be triggered when a new line is created 
        # keeps the value in float
        for i in range(1,501):
            field = f'variant_quantiy_{i}'
            try:
                val = float(self[field]) 
                self[field] = f"{val:.2f}"
            except ValueError:
                self[field] = '0.00'

    @api.onchange('col_product_id')
    def onchange_col_product_id(self):
        return {'domain':{
            'col_product_id': [('id', 'not in', [x.col_product_id.id for x in self.worksheet_id.bom_lines])],}
            }

    def apply_all(self):   
        # apply same value only to loaded variants columns  
        for i in range(2,self.worksheet_id.variant_count+1):
            val = f"variant_quantiy_{i}"
            self[val] = self.variant_quantiy_1
        for i in range(self.worksheet_id.variant_count+1,501):
            val = f"variant_quantiy_{i}"
            self[val] = '0.00'
            
    
    @api.onchange('cols_product_id')
    def onchange_cols_product_id(self):
        # self.bom_operation_id = self.cols_product_id
        if self.cols_product_id:
            operations_id = self.env['operation.name.master'].search([('product_categ_config','in',self.cols_product_id.categ_id.id),('id','in',self.worksheet_id.consumption_operation_ids.ids)])
            if operations_id:
                self.bom_operation_id = operations_id[0].id
        self.col_product_id = self.cols_product_id
        
        
    @api.onchange('cols_accessories_product_id')
    def onchange_cols_accessories_product_id(self):
        if self.cols_accessories_product_id:
            operations_id = self.env['operation.name.master'].search([('product_categ_config','in',self.cols_accessories_product_id.categ_id.id),('id','in',self.worksheet_id.consumption_operation_ids.ids)])
            if operations_id:
                self.bom_operation_id = operations_id[0].id
        self.col_product_id = self.cols_accessories_product_id
    
    @api.onchange('cols_thread_product_id')
    def onchange_cols_thread_product_id(self):
        if self.cols_thread_product_id:
            operations_id = self.env['operation.name.master'].search([('product_categ_config','in',self.cols_thread_product_id.categ_id.id),('id','in',self.worksheet_id.consumption_operation_ids.ids)])
            if operations_id:
                self.bom_operation_id = operations_id[0].id
        self.col_product_id = self.cols_thread_product_id
        
    @api.onchange('cols_packing_material_product_id')
    def onchange_cols_packing_material_product_id(self):
        if self.cols_packing_material_product_id:
            operations_id = self.env['operation.name.master'].search([('product_categ_config','in',self.cols_packing_material_product_id.categ_id.id),('id','in',self.worksheet_id.consumption_operation_ids.ids)])
            if operations_id:
                self.bom_operation_id = operations_id[0].id
        self.col_product_id = self.cols_packing_material_product_id

    def get_variant_quantity_fields(self):
        # Print all field names and collect only those starting with 'variant_quantity_'
        variant_fields = []
        for field in self.env['consolidate.bom.line']._fields.values():
            print("Checking Field:", field.name)  # 🔍 Debug line
            if field.name.startswith('variant_quantiy_'):
                variant_fields.append(field.name)
        print("Final Variant Fields:", variant_fields)  # ✅ Final output
        return variant_fields