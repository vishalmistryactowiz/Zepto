import json
import gzip
from parsel import Selector

def read_data(file_path):
    with gzip.open(file_path, 'rt', encoding='utf-8') as file:
        data = json.load(file)
    return data

def parser(data):
    results = []
    selector = Selector(text=json.dumps(data))
    for widget in selector.jmespath("layout"):
        items = widget.jmespath("data.resolver.data.items")
        for i in items:
            result = {}
            pro = i.jmespath("productResponse")
            # product
            result["product_id"] = pro.jmespath("product.id").get()
            result["product_name"] = pro.jmespath("product.name").get()
            result["brand"] = pro.jmespath("product.brand").get()
            result["brandId"] = pro.jmespath("product.brandId").get()
            result["countryOfOrigin"] = pro.jmespath("product.countryOfOrigin").get()
            result["description"] = pro.jmespath("product.description").get()
            result["manufacturer_Name"] = pro.jmespath("product.manufacturerName").get()
            result["manufacturer_Address"] = pro.jmespath("product.manufacturerAddress").get()
            # variant
            result["variant_id"] = pro.jmespath("productVariant.id").get()
            result["packsize"] = pro.jmespath("productVariant.packsize").get()
            result["weightInGms"] = pro.jmespath("productVariant.weightInGms").get()
            result["unitOfMeasure"] = pro.jmespath("productVariant.unitOfMeasure").get()
            result["fssaiLicense"] = pro.jmespath("productVariant.fssaiLicense").get()
            # image
            result["image_path"] = pro.jmespath("productVariant.images[0].path").get()
            # rating
            result["averageRating"] = pro.jmespath("productVariant.ratingSummary.averageRating").get()
            result["totalRatings"] = pro.jmespath("productVariant.ratingSummary.totalRatings").get()
            # pricing
            result["mrp"] = pro.jmespath("mrp").get()
            result["selling_price"] = pro.jmespath("sellingPrice").get()
            result["discount_selling_price"] = pro.jmespath("discountedSellingPrice").get()
            result["discountPercent"] = pro.jmespath("discountPercent").get()
            result["discountAmount"] = pro.jmespath("discountAmount").get()
            # stock
            result["out_Of_Stock"] = pro.jmespath("outOfStock").get()
            result["quantity"] = pro.jmespath("quantity").get()
            # category
            result["primaryCategoryName"] = pro.jmespath("primaryCategoryName").get()
            result["primaryCategoryId"] = pro.jmespath("primaryCategoryId").get()

            results.append(result)
    return results

# def writes(data):
#     with open("zepto.json", "w", encoding="utf-8") as f:
#         json.dump(data, f, indent=4)
