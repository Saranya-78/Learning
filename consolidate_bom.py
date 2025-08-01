import logging
from odoo import models, fields, api, _
from odoo.exceptions import UserError
import math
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
    ##############################################################################

    @api.model
    def create(self, vals):
        """Override create method to set name if not provided"""
        if not vals.get('name'):
            vals['name'] = self.env['ir.sequence'].next_by_code('consolidate.bom.worksheet') or _('New')
        return super(ConsolidateBom, self).create(vals)

    def action_submit_for_approval(self):
        """Submit for approval"""
        self.write({'state': 'to approve'})

    def action_approve(self):
        """Approve the consolidated BOM"""
        self.write({'state': 'approved'})

    def action_reject(self):
        """Reject the consolidated BOM"""
        self.write({'state': 'reject'})

    def action_reset_to_draft(self):
        """Reset to draft state"""
        self.write({'state': 'draft'})

    @api.onchange('finished_product_id')
    def _onchange_finished_product(self):
        """Update variant count when finished product changes"""
        if self.finished_product_id:
            variants = self.finished_product_id.product_variant_ids
            self.variant_count = len(variants)

    def get_variant_products(self):
        """Get all variant products for the finished product"""
        if self.finished_product_id:
            return self.finished_product_id.product_variant_ids
        return self.env['product.product']

    def consolidate_bom_components(self):
        """Consolidate BOM components from all variants"""
        if not self.finished_product_id:
            raise UserError(_("Please select a finished product first."))
        
        # Get all variants
        variants = self.get_variant_products()
        if not variants:
            raise UserError(_("No variants found for the selected finished product."))
        
        # Collect all BOMs
        boms = self.env['mrp.bom']
        for variant in variants:
            bom = self.env['mrp.bom'].search([
                ('product_tmpl_id', '=', self.finished_product_id.id),
                ('product_id', '=', variant.id)
            ], limit=1)
            if bom:
                boms |= bom
        
        self.bom_ids = boms
        return True