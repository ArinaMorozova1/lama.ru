import stripe
from django.shortcuts import HttpResponseRedirect
from django.http import HttpResponse
from django.urls import reverse, reverse_lazy
from django.views.generic.base import TemplateView
from django.views.generic.edit import CreateView
from django.views.generic.list import ListView
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings


from common.views import TitleMixin

from .forms import OrderForm
from .models import Order

stripe.api_key = settings.STRIPE_SECRET_KEY

class SuccessTemplateView(TitleMixin, TemplateView):
    template_name = 'orders/payment_confirmation.html'

class CanceledTemplateView(TitleMixin, TemplateView):
    template_name = 'orders/canceled.html'

class ShippingView(TitleMixin, CreateView):
    template_name = 'orders/shipping.html'
    form_class = OrderForm
    success_url = reverse_lazy('payment_confirmation')
    title = 'shipping'

    def post(self, request, *args, **kwargs):
        super(ShippingView, self).post(request, *args, **kwargs)
        order_id = int(self.object.id)
        order = Order.objects.get(id=order_id)
        order.update_after_payment()
        checkout_session = stripe.checkout.Session.create(
            line_items=[
                {
                    # Provide the exact Price ID (for example, pr_1234) of the product you want to sell
                    'price': 'price_1Nr0xtHBkggl3V99NXu8Ar2R',
                    'quantity': 1,
                },
            ],
            mode='payment',
            success_url='{}{}'.format(settings.DOMAIN_NAME, reverse('orders:order_success')),
            cancel_url=YOUR_DOMAIN + '/cancel.html',
        )
        return HttpResponseRedirect(reverse('payment_confirmation'))
    
    def form_valid(self, form):
        form.instance.initiator = self.request.user
        return super(ShippingView, self).form_valid(form)


class PaymentConfirmationView(TitleMixin, TemplateView):
    template_name = 'orders/payment_confirmation.html'
    title = 'payment confirmation'


class OrdersProfileView(TitleMixin, ListView):
    model = Order
    template_name = 'orders/orders.html'
    title = 'orders'

    def get_context_data(self,  *, object_list=None, **kwargs):
        context = super(OrdersProfileView, self).get_context_data()
        context['data'] = Order.objects.filter(initiator=self.request.user).last()
        return context

@csrf_exempt
def stripe_webhook_view(request):
  payload = request.body

  # For now, you only need to print out the webhook payload so you can see
  # the structure.
  print(payload)

  return HttpResponse(status=200)
