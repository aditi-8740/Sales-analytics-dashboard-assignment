import { useEffect, useState } from "react";
import axios from "axios";
import RevenueChart from "../components/RevenueChart";
import CategoryChart from "../components/CategoryChart";
import TopCustomers from "../components/TopCustomers";
import RegionSummary from "../components/RegionSummary";

function Dashboard() {

  const [revenue, setRevenue] = useState([]);
  const [customers, setCustomers] = useState([]);
  const [categories, setCategories] = useState([]);
  const [regions, setRegions] = useState([]);

  useEffect(() => {
    fetchData();
  }, []);

  async function fetchData() {
    try {

      const revenueRes = await axios.get("http://localhost:8000/api/revenue");
      const customerRes = await axios.get("http://localhost:8000/api/top-customers");
      const categoryRes = await axios.get("http://localhost:8000/api/categories");
      const regionRes = await axios.get("http://localhost:8000/api/regions");

      setRevenue(revenueRes.data);
      setCustomers(customerRes.data);
      setCategories(categoryRes.data);
      setRegions(regionRes.data);

    } catch (error) {
      console.error(error);
    }
  }

  return (
  <div style={{padding:"20px"}}>

    <h1>Sales Analytics Dashboard</h1>

    <h2>Revenue Chart</h2>
    <RevenueChart data={revenue} />

    <h2>Category Performance</h2>
    <CategoryChart data={categories} />

    <h2>Top Customers</h2>
    <TopCustomers data={customers} />

    <h2>Region Summary</h2>
    <RegionSummary data={regions} />

  </div>
);
}

export default Dashboard;