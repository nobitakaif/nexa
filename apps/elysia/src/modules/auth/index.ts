import Elysia, { status } from "elysia";
import { AuthModel } from "./models";
import { AuthService } from "./service";
import { jwt } from "@elysia/jwt"

export const auth = new Elysia({ prefix: "/auth" })
    .post("/signup", async ({ body }) => {
        const res = await AuthService.emailSignup(body)
        if ('id' in res) {
            return status(200, {
                id: res.id,
                msg: res.msg
            })
        }
        return {
            msg: res.msg
        }
    }, {
        body: AuthModel.emailSchemaSignup,
        response: {
            200: AuthModel.emailSignupSuccess,
            400: AuthModel.emailSignupFailed
        }
    })
    .use(jwt({
        name: 'jwt',
        secret: process.env.JWT_SECRET!
    }))
    .post("/signin", async ({ body, cookie: { auth }, jwt, set }) => {
        const res = await AuthService.emailSignin(body)

        if ('id' in res) {
            const token = jwt.sign({ userId: res.id })

            auth.set({
                value: token,
                httpOnly: true,
                maxAge: 7 * 84600,
                path: "/"
            })

            return {
                msg: res.msg,

            }
        }

        set.status = 400
        return {
            msg: res.msg
        }
    }, {
        body: AuthModel.emailSigninSchema,
        response: {
            200: AuthModel.emailSigninSuccess,
            400: AuthModel.emailSigninFailed
        }
    })