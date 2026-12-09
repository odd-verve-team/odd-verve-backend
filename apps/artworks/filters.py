import django_filters
from django.db.models import F

from apps.artworks.models import (
    Artwork,
    StatusTextChoices,
    CategoryTextChoices,
    MediumTextChoices,
)


class ChoiceInFilter(django_filters.BaseInFilter, django_filters.ChoiceFilter):
    pass


class StatusInFilter(ChoiceInFilter):
    pass


class CaseInSensitiveChoiceInFilter(ChoiceInFilter):
    def filter(self, qs, value):
        if value is None:
            return qs
        field = self.field_name
        if isinstance(value, str):
            return qs.filter(**{field: value.strip().lower()})
        if isinstance(value, list):
            values = [item.strip().lower() for item in value if isinstance(item, str)]
            if not values:
                return qs
            return qs.filter(**{f"{field}__in": values})
        return qs


class ArtworkFilter(django_filters.FilterSet):
    artist = django_filters.NumberFilter(lookup_expr="exact")
    is_featured = django_filters.BooleanFilter()
    status = StatusInFilter(lookup_expr="in", choices=StatusTextChoices.choices)
    price_lte = django_filters.NumberFilter(field_name="price", lookup_expr="lte")
    year_lte = django_filters.NumberFilter(field_name="year", lookup_expr="lte")
    category = CaseInSensitiveChoiceInFilter(choices=CategoryTextChoices.choices)
    medium = CaseInSensitiveChoiceInFilter(choices=MediumTextChoices)
    size = django_filters.CharFilter(method="filter_by_size")
    sort = django_filters.CharFilter(method="filter_by_sort")

    def filter_by_size(self, queryset, name, value):
        try:
            value = value.split(",")
            for size in value:
                painting_length, painting_width = size.split("x")
                painting_length, painting_width = (
                    painting_length.strip(),
                    painting_width.strip(),
                )
                if painting_length.isdigit() and painting_width.isdigit():
                    return queryset.filter(
                        painting_length=painting_length, painting_width=painting_width
                    )
            return queryset
        except Exception:
            return queryset

    def filter_by_sort(self, queryset, name, value):
        mapping = {
            "price_asc": "price",
            "price_desc": "-price",
            "date_asc": "created_at",
            "date_desc": "-created_at",
            "year_asc": "year",
            "year_desc": "-year",
            "size_asc": "size",
            "size_desc": "-size",
        }

        order_fields = value.split(",")

        order_list = []
        for field in order_fields:
            mapped_field = mapping.get(field.strip())
            if mapped_field in ("size", "-size"):
                queryset = queryset.annotate(
                    size=F("painting_length") * F("painting_width")
                )
                order_list.append(mapped_field)
            elif mapped_field:
                order_list.append(mapped_field)

        queryset = queryset.order_by(*order_list)
        return queryset


    class Meta:
        model = Artwork
        fields = (
            "is_featured",
            "status",
            "price_lte",
            "year_lte",
            "category",
            "medium",
            "size",
            "sort",
        )
