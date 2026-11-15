import apache_beam as beam
import csv
import logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s'
)

logging.info('Pipeline started')

def parse_row(line):
    fields = next(csv.reader([line]))
    return {
        'order_id': fields[0],
        'city': fields[1].strip().title(),
        'quantity': fields[2],
        'price': fields[3]
    }


def is_valid(row):
    try:
        quantity = int(row['quantity'])
        price = float(row['price'])
        return quantity > 0 and price > 0
    except (ValueError, TypeError):
        return False


with beam.Pipeline() as pipeline:
    (
        pipeline
        | 'Read CSV' >> beam.io.ReadFromText(
            'data/sales.csv',
            skip_header_lines=1
        )
        | 'Parse rows' >> beam.Map(parse_row)
        | 'Keep valid rows' >> beam.Filter(is_valid)

        # City ko key aur total amount ko value banate hain
        | 'City and amount' >> beam.Map(
            lambda r: (
                r['city'],
                int(r['quantity']) * float(r['price'])
            )
        )

        # Har city ki sales add karte hain
        | 'Total by city' >> beam.CombinePerKey(sum)

        # Output ko CSV format mein convert karte hain
        | 'Format' >> beam.Map(
            lambda x: f"{x[0]},{x[1]}"
        )

        | 'Write summary' >> beam.io.WriteToText(
            'output/city_sales',
            file_name_suffix='.csv',
            header='city,total_sales'
        )
    )
    logging.info('Pipeline finished')
    