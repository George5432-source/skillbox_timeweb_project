from timeit import default_timer
from .forms import GroupForm
from django.shortcuts import redirect
from django.contrib.auth.models import Group, Permission
from django.http import HttpResponse, HttpRequest, HttpResponseRedirect
from django.shortcuts import render, reverse
from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView, UpdateView, DeleteView, CreateView, View
from .models import Product, Order, ProductImage
from .forms import OrderForm, ProductForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin, PermissionRequiredMixin
from django.http import JsonResponse
from django.contrib.auth.decorators import user_passes_test
from django.utils.decorators import method_decorator
from django.shortcuts import get_object_or_404





def shop_index(request: HttpRequest):
    products = [
        ('Laptop', 1999),
        ('Desktop', 2999),
        ('Smartphone', 999),
    ]
    context = {
        "time_running": default_timer(),
        "products": products,
    }
    return render(request, 'shopapp/shop-index.html', context=context)




class OrderUpdateView(UpdateView):
    model = Order
    form_class = OrderForm
    template_name_suffix = "_update_form"

    def get_queryset(self):
        return Order.objects.prefetch_related("products")

    def get_success_url(self):
        return reverse('shopapp:order_detail',
                       kwargs={"pk": self.object.pk})


class OrderCreateView(CreateView):
    model = Order
    form_class = OrderForm
    template_name_suffix = "_create_form"

    def form_valid(self, form):
        # assign the logged-in user to the order
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('shopapp:order_detail',
                       kwargs={"pk": self.object.pk})



class GroupsListView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        context = {
            'form': GroupForm(),
            "groups": Group.objects.prefetch_related('permissions').all(),
        }
        return render(request, 'shopapp/groups-list.html', context=context)
    def post(self, request: HttpRequest) -> HttpResponse:
        form = GroupForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect(request.path)









class OrderListView(ListView):
    template_name = "shopapp/order_list.html"
    model = Order
    context_object_name = "orders"  # matches FBV context key

    def get_queryset(self):
        return (
            Order.objects
            .select_related("user")
            .prefetch_related("products")
            .all()
        )



class OrderDetailView(DetailView):
    template_name = "shopapp/order_detail.html"
    model = Order
    context_object_name = "order"

    def get_queryset(self):
        # Optimize related lookups just like in the list view
        return (
            Order.objects
            .select_related("user")
            .prefetch_related("products")
        )


class OrderDeleteView(DeleteView):
    model = Order
    template_name_suffix = "_confirm_delete"

    def get_success_url(self):
        return reverse('shopapp:order_list')


class ProductDetailsView(DetailView):
    template_name = "shopapp/products_details.html"
    queryset = Product.objects.prefetch_related("images")
    context_object_name = "product"


class ProductsListView(ListView):

    template_name = "shopapp/products_list.html"
    model = Product
    context_object_name = "products"
    queryset = Product.objects.filter(archived=False)


class ProductCreateView(PermissionRequiredMixin, CreateView):
    permission_required = "shopapp.add_product"
    model = Product
    form_class = ProductForm
    template_name_suffix = "_create_form"

    def get_success_url(self):
        return reverse('shopapp:product_details', kwargs={"pk": self.object.pk})

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class ProductUpdateView(UserPassesTestMixin, UpdateView):
    model = Product
    fields = ["name", "price", "description", "discount", "preview"]
    template_name_suffix = "_update_form"

    def get_success_url(self):
        return reverse('shopapp:product_details', kwargs={"pk": self.object.pk})

    def form_valid(self, form):
        """
        Handle valid form submission and save related product images.
        """
        response = super().form_valid(form)

        images = form.files.getlist("images")
        for image in images:
            ProductImage.objects.create(
                product=self.object,
                image=image
            )

        return response

    def test_func(self):
        user = self.request.user
        product = self.get_object()

        # Superuser can edit anything
        if user.is_superuser:
            return True

        # Allow edit only if user created the product
        return product.created_by == user




class ProductDeleteView(DeleteView):
    model = Product

    def get_success_url(self):
        return reverse_lazy("shopapp:products_list")

    def form_valid(self, form):
        success_url = self.get_success_url()
        self.object.archived = True
        self.object.save()
        return HttpResponseRedirect(success_url)


class OrdersListView(ListView):
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )





@method_decorator(user_passes_test(lambda u: u.is_staff), name='dispatch')
class OrdersExportView(View):
    def get(self, request):
        orders_data = []
        for order in Order.objects.all():
            orders_data.append({
                "id": order.id,
                "delivery_address": order.delivery_address,
                "promocode": order.promocode,
                "user_id": order.user_id,
                "products": list(order.products.values_list("id", flat=True)),
            })
        return JsonResponse({"orders": orders_data})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    image_count = product.images.count()
    return render(request, "shopapp/product_detail.html", {
        "product": product,
        "image_count": image_count
    })