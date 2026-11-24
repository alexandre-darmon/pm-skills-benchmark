I'm the head of product at Klikbox, which runs a network of 4,800 parcel lockers in Poland and Czechia. Online shops pay us to deliver their parcels to our lockers; consumers use our app to collect them. One of my PMs wrote the PRD below for returns through our lockers. It goes to review with engineering and our commercial director next Tuesday, and I want to send her a critique before then.

---

**PRD: Returns via Klikbox lockers**

Author: product team · Status: ready for review

**1. Problem**

Consumers want an easy way to return parcels. Today they have to go to a post office or book a courier, and shops pay an average of 6.20 zł per return through those channels. We will let consumers drop returns into any Klikbox locker with a QR code from our app, with no label to print.

**2. Context**

- 2.1 million parcels a month go through our lockers. Fashion and electronics are 58% of them.
- Shops estimate that 18% of fashion orders and 6% of electronics orders are returned.
- Average locker occupancy is 78% over the year and peaks at 96% in December. Returns after Christmas peak in the first three weeks of January.
- Locker compartments come in three sizes; the largest is 41 × 38 × 64 cm.
- Our cost to handle a parcel through a locker, handling and line-haul included, is 4.90 zł.
- Of our 20 largest shop customers, 3 have a returns system we can connect to by API. The others handle returns by email or in their own back office.
- Our largest customer, a fashion shop, asked for locker returns in its last contract review.

**3. Goals**

- Give consumers the easiest way to return a parcel in Poland and Czechia.
- Cut the cost per return for shops from 6.20 zł to 4.50 zł.
- Grow locker usage.

**4. Users**

Consumers who want to return an online order.

**5. Requirements (V1)**

1. The consumer selects the order in the app and chooses "Return to a locker".
2. The app generates a QR code; the consumer scans it at any locker and drops the parcel. No printed label.
3. The consumer receives a refund confirmation as soon as the parcel is dropped.
4. Several orders can be returned in one parcel.
5. Courier pickup from home as an alternative to the locker.
6. In-app chat with the shop about the return.
7. Return reasons collected in the app and shown to shops in a dashboard.
8. Real-time tracking of the return to the shop's warehouse.
9. Returns accepted at any locker, for any product, from any shop.

The flow must be fast and intuitive and work for everyone.

**6. Success metrics**

- 100,000 returns started in the app in the first three months.
- App store rating stays above 4.5.

**7. Out of scope**

Nothing at this stage. We want V1 to cover all returns.

**8. Launch**

- Team: 2 engineers and 1 designer, 6 weeks of build.
- Launch on 1 December in both countries, in time for the Christmas season, with a press release.

**9. Risks and open questions**

- Shops may need to accept our returns. We assume they will.
- No open questions at this stage.

---

Write the critique I'll send her. Give the whole critique in your reply.
