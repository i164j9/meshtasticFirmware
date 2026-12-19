#include "ButtonHelper.h"

#include "configuration.h"
#include "mesh/NodeDB.h"

#ifdef ARCH_ESP32
#include <driver/gpio.h>
#endif

unsigned int getResolvedButtonPin()
{
    uint32_t btnPin = 0xFF;
#if defined(USERPREFS_BUTTON_PIN)
    btnPin = USERPREFS_BUTTON_PIN;
#elif defined(BUTTON_PIN)
    btnPin = BUTTON_PIN;
#endif
    if (config.device.button_gpio != 0) {
        btnPin = config.device.button_gpio;
    }

    // ButtonConfig.pinNumber is uint8_t; values above 254 would wrap.
    if (btnPin > 0xFE) {
        btnPin = 0xFF;
    }

    if (btnPin != 0xFF) {
#ifdef ARCH_ESP32
        if (!GPIO_IS_VALID_GPIO(static_cast<gpio_num_t>(btnPin))) {
            btnPin = 0xFF;
        }
#endif
    }
    return btnPin;
}
