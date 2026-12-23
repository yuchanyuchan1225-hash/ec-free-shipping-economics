"""Tax-exclusive, single-parcel contribution model; no causal forecast."""
import math

def calculate(sales, orders, margin, cost, fee, waiver, threshold):
    vals=(sales,orders,margin,cost,fee,waiver,threshold)
    if not all(math.isfinite(v) for v in vals) or min(vals)<0 or orders<=0 or int(orders)!=orders or not 0<margin<=1 or waiver>1:
        raise ValueError('Invalid inputs: positive integer orders, margin (0,1], waiver [0,1], nonnegative finite amounts required')
    aov=sales/orders
    before=sales*margin+orders*(fee-cost)
    after=sales*margin+orders*(fee*(1-waiver)-cost)
    unit=after/orders
    loss=orders*fee*waiver
    extra=0 if loss==0 else math.ceil(loss/unit) if unit>0 else None
    return dict(aov=aov,before=before,after=after,minimum_threshold=math.ceil(cost/margin),threshold_contribution=threshold*margin-cost,extra_orders=extra,extra_sales=None if extra is None else extra*aov,growth_rate=None if extra is None else extra/orders)

if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('sales','orders','margin','cost','fee','waiver','threshold'): p.add_argument('--'+k,type=float,required=True)
    print(json.dumps(calculate(**vars(p.parse_args())),indent=2,allow_nan=False))
