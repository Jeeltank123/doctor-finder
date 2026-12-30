# Section A: Conceptual Understanding

1. Why REST APIs suit mobile and frontend-heavy apps
The server sends data (usually JSON) instead of full HTML pages, so responses are small and one backend can serve web, Android and iOS. Frontend and backend can be developed and deployed separately. REST is stateless: each request carries what the server needs, which makes scaling easier. It uses standard HTTP methods and status codes, so any client can consume it.

2. Serializers as a validation layer
A serializer converts model objects to JSON and incoming JSON back to Python data. `is_valid()` checks types, required fields and max lengths before anything is saved; failures appear in `serializer.errors` and DRF returns 400.
For a custom field rule, write `validate_<field_name>(self, value)`, raise `serializers.ValidationError` on bad input and return the value otherwise (see `validate_name`). For rules involving several fields, override `validate(self, attrs)`.

3. 201 Created vs 200 OK
200 means the request succeeded (GET, PUT, PATCH). 201 means a new resource was created (POST). Clients can act on the code without reading the body, and logs and tests become clearer. Related codes: 204 for delete, 400 for invalid data, 404 for not found.

4. Why paginate the doctor list
Without pagination every row is read, serialized and sent in one response, which costs database time, server memory and bandwidth. With it, the database runs a LIMIT/OFFSET query and returns only one page. Two costs remain: DRF also runs a COUNT query, and large offsets get slow because skipped rows are still scanned. Cursor pagination helps for very large tables. A stable ordering is needed so records don't repeat across pages.

5. ViewSets vs APIView
With APIView you write get, post, put and delete yourself and map each URL. ModelViewSet provides list, retrieve, create, update, partial_update and destroy from a queryset and a serializer, and a router generates the URLs. APIView is better when the logic is unusual and you want full control.

6. transaction.atomic
All database writes inside the block succeed together or are all rolled back if an exception leaves the block. Example: creating a Doctor, then a DoctorProfile and clinic timings. If the timings fail, no half-created doctor remains. A single insert is already atomic on its own, so the benefit appears when there are two or more related writes.
