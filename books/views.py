from django.http.response import HttpResponse,JsonResponse

def books_list(request):
    book_list = '1.Animal farm / 2.The great Gatsby / 3.Partners in crime'
    return HttpResponse(book_list)

def books_list_json(request):
    book_dict = {
        '1' : 'Animal farm',
        '2' : 'The great Gatsby',
        '3' : 'Partners in crime'
    }
    return JsonResponse(book_dict, safe=False)