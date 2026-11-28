package demo

import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Test

class HelloTest {
    @Test
    fun greets() {
        assertEquals("hi a", Hello.hi("a"))
    }
}
