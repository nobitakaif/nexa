import { t, UnwrapSchema } from "elysia";


export namespace AuthModel{
    export const emailSchemaSignup = t.Object({
        name : t.String({minLength : 4, maxLength : 40}),
        email  : t.String({format : "email"}),
        password : t.String({minLength : 8, maxLength : 60}) 
    })
    export type EmailSchemaSignup = UnwrapSchema<typeof emailSchemaSignup>

    export const emailSignupSuccess = t.Object({
        id : t.String(),
        msg : t.String()
    })
    export type EmailSignupSuccess = UnwrapSchema<typeof emailSignupSuccess>

    export const emailSignupFailed = t.Object({
        error : t.Optional(t.Any()),
        msg : t.String()
    })
    export type EmailSignupFailed = UnwrapSchema<typeof emailSignupFailed>

    export const emailSigninSchema = t.Object({
        email : t.String({format : "email"}),
        password : t.String({maxLength : 60, minLength : 8})
    })
    export type EmailSigninSchema = UnwrapSchema<typeof emailSigninSchema>

    export const emailSigninSuccess = t.Object({
        msg : t.String(),
        id : t.String()
    })
    export type EmailSigninSuccess = UnwrapSchema<typeof emailSigninSuccess>

    export const emailSigninFailed = t.Object({
        error : t.Optional(t.Any()),
        msg : t.String()
    })
    export type EmailSigninFailed = UnwrapSchema<typeof emailSigninFailed>
    
}