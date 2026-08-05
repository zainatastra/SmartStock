from decimal import Decimal

from app.repositories.report_repository import ReportRepository


class ReportService:
    @staticmethod
    def get_summary() -> dict:
        summary = ReportRepository.get_summary()

        return {
            "total_products": int(
                summary.get("total_products") or 0
            ),
            "total_stock_units": int(
                summary.get("total_stock_units") or 0
            ),
            "stock_value": Decimal(
                str(summary.get("stock_value") or 0)
            ),
            "low_stock_products": int(
                summary.get("low_stock_products") or 0
            ),
            "total_sales": int(
                summary.get("total_sales") or 0
            ),
            "total_revenue": Decimal(
                str(summary.get("total_revenue") or 0)
            ),
            "total_received": Decimal(
                str(summary.get("total_received") or 0)
            ),
            "total_outstanding": Decimal(
                str(summary.get("total_outstanding") or 0)
            ),
        }

    @staticmethod
    def get_low_stock_products() -> list[dict]:
        return ReportRepository.get_low_stock_products()

    @staticmethod
    def get_sales_report() -> list[dict]:
        return ReportRepository.get_sales_report()

    @staticmethod
    def get_stock_report() -> list[dict]:
        return ReportRepository.get_stock_report()