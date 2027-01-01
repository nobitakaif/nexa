
import { Elysia } from "elysia";
import { auth } from "./modules/auth";

export const app = new Elysia()
    .get("/health", ()=>{
        return {
            msg : "server is up and running"
        }
    })
    .use(auth)

export type App = typeof app

