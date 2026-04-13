import random
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from .models import Category, Occasion, Product
from cart.forms import CartAddProductForm


def build_pagination_items(page_obj):
    total_pages = page_obj.paginator.num_pages
    current_page = page_obj.number

    if total_pages <= 5:
        return list(range(1, total_pages + 1))

    pages = {1, total_pages}

    if current_page <= 2:
        pages.update({2, 3})
    elif current_page >= total_pages - 1:
        pages.update({total_pages - 2, total_pages - 1})
    else:
        pages.update({current_page - 1, current_page, current_page + 1})

    items = []
    previous_page = None

    for page in sorted(page for page in pages if 1 <= page <= total_pages):
        if previous_page is not None and page - previous_page > 1:
            items.append(None)
        items.append(page)
        previous_page = page

    return items


def home(request):
    base_qs = Product.objects.filter(is_available=True, is_featured=True)

    ids = list(base_qs.values_list("id", flat=True))
    chosen_ids = random.sample(ids, min(6, len(ids))) if ids else []

    featured_products = (
        Product.objects.filter(id__in=chosen_ids)
        .select_related("category")
        .prefetch_related("images")
    )

    return render(request, "home.html", {
        "featured_products": featured_products
    })


def product_list(request):
    products = (
        Product.objects.filter(is_available=True)
        .select_related("category")
        .prefetch_related("images", "occasions")
    )

    categories = Category.objects.all()
    occasions = Occasion.objects.all()

    category_slug = request.GET.get("category")
    occasion_slug = request.GET.get("occasion")
    min_price = request.GET.get("min_price")
    max_price = request.GET.get("max_price")
    featured_only = request.GET.get("featured")
    in_stock_only = request.GET.get("in_stock")
    sort = request.GET.get("sort")

    if category_slug:
        products = products.filter(category__slug=category_slug)

    if occasion_slug:
        products = products.filter(occasions__slug=occasion_slug)

    products = products.distinct()

    if min_price:
        try:
            products = products.filter(price__gte=min_price)
        except ValueError:
            pass

    if max_price:
        try:
            products = products.filter(price__lte=max_price)
        except ValueError:
            pass

    if featured_only == "1":
        products = products.filter(is_featured=True)

    if in_stock_only == "1":
        products = products.filter(stock__gt=0)

    if sort == "price_asc":
        products = products.order_by("price")
    elif sort == "price_desc":
        products = products.order_by("-price")
    elif sort == "name_asc":
        products = products.order_by("name")
    elif sort == "name_desc":
        products = products.order_by("-name")
    else:
        products = products.order_by("-is_featured", "name")

    paginator = Paginator(products, 9)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    query_params = request.GET.copy()
    query_params.pop("page", None)
    pagination_query = query_params.urlencode()

    context = {
        "products": page_obj,
        "page_obj": page_obj,
        "pagination_items": build_pagination_items(page_obj),
        "pagination_suffix": f"&{pagination_query}" if pagination_query else "",
        "categories": categories,
        "occasions": occasions,
        "current_category": category_slug,
        "current_occasion": occasion_slug,
        "current_min_price": min_price,
        "current_max_price": max_price,
        "current_featured": featured_only,
        "current_in_stock": in_stock_only,
        "current_sort": sort,
    }

    return render(request, "products/product_list.html", context)


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related("category").prefetch_related("images", "occasions"),
        slug=slug,
        is_available=True,
    )
    product_images = list(product.images.all())
    main_image = next((image for image in product_images if image.is_main), None)

    if main_image is None and product_images:
        main_image = product_images[0]

    main_image_index = next(
        (index for index, image in enumerate(product_images) if main_image and image.pk == main_image.pk),
        0,
    )

    cart_product_form = CartAddProductForm()

    context = {
        "product": product,
        "product_images": product_images,
        "main_image": main_image,
        "main_image_index": main_image_index,
        "cart_product_form": cart_product_form,
    }
    return render(request, "products/product_detail.html", context)
