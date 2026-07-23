{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyMxGVM/XrFcXEGaTqJ896K3",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/a89352892-spec/laiter-server/blob/main/Telegram-bot.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 5,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/",
          "height": 821
        },
        "id": "SMDdgkw7FI14",
        "outputId": "c52db54e-a38e-4de6-f784-04f4bad4d773"
      },
      "outputs": [
        {
          "output_type": "error",
          "ename": "ModuleNotFoundError",
          "evalue": "No module named 'aiogram'",
          "traceback": [
            "\u001b[0;31m---------------------------------------------------------------------------\u001b[0m",
            "\u001b[0;31mModuleNotFoundError\u001b[0m                       Traceback (most recent call last)",
            "\u001b[0;32m/tmp/ipykernel_2629/2056827229.py\u001b[0m in \u001b[0;36m<cell line: 0>\u001b[0;34m()\u001b[0m\n\u001b[1;32m      1\u001b[0m \u001b[0;32mimport\u001b[0m \u001b[0masyncio\u001b[0m\u001b[0;34m\u001b[0m\u001b[0;34m\u001b[0m\u001b[0m\n\u001b[0;32m----> 2\u001b[0;31m \u001b[0;32mfrom\u001b[0m \u001b[0maiogram\u001b[0m \u001b[0;32mimport\u001b[0m \u001b[0mBot\u001b[0m\u001b[0;34m,\u001b[0m \u001b[0mDispatcher\u001b[0m\u001b[0;34m,\u001b[0m \u001b[0mtypes\u001b[0m\u001b[0;34m\u001b[0m\u001b[0;34m\u001b[0m\u001b[0m\n\u001b[0m\u001b[1;32m      3\u001b[0m \u001b[0;32mfrom\u001b[0m \u001b[0maiogram\u001b[0m\u001b[0;34m.\u001b[0m\u001b[0mtypes\u001b[0m \u001b[0;32mimport\u001b[0m \u001b[0mInlineKeyboardMarkup\u001b[0m\u001b[0;34m,\u001b[0m \u001b[0mInlineKeyboardButton\u001b[0m\u001b[0;34m\u001b[0m\u001b[0;34m\u001b[0m\u001b[0m\n\u001b[1;32m      4\u001b[0m \u001b[0;32mfrom\u001b[0m \u001b[0maiogram\u001b[0m\u001b[0;34m.\u001b[0m\u001b[0mfilters\u001b[0m \u001b[0;32mimport\u001b[0m \u001b[0mCommand\u001b[0m\u001b[0;34m\u001b[0m\u001b[0;34m\u001b[0m\u001b[0m\n\u001b[1;32m      5\u001b[0m \u001b[0;34m\u001b[0m\u001b[0m\n",
            "\u001b[0;31mModuleNotFoundError\u001b[0m: No module named 'aiogram'",
            "",
            "\u001b[0;31m---------------------------------------------------------------------------\u001b[0;32m\nNOTE: If your import is failing due to a missing package, you can\nmanually install dependencies using either !pip or !apt.\n\nTo view examples of installing some common dependencies, click the\n\"Open Examples\" button below.\n\u001b[0;31m---------------------------------------------------------------------------\u001b[0m\n"
          ],
          "errorDetails": {
            "actions": [
              {
                "action": "open_url",
                "actionText": "Open Examples",
                "url": "/notebooks/snippets/importing_libraries.ipynb"
              }
            ]
          }
        }
      ],
      "source": [
        "import asyncio\n",
        "from aiogram import Bot, Dispatcher, types\n",
        "from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton\n",
        "from aiogram.filters import Command\n",
        "\n",
        "BOT_TOKEN = \"8608579686:AAFY88tzI2hPu2Q06GIAktgTdBrNu5pMOa4\"\n",
        "\n",
        "bot = Bot(token=BOT_TOKEN)\n",
        "dp = Dispatcher()\n",
        "\n",
        "@dp.message(Command(\"start\"))\n",
        "async def start_handler(message: types.Message):\n",
        "    keyboard = InlineKeyboardMarkup(\n",
        "        inline_keyboard=[\n",
        "            [InlineKeyboardButton(text=\"VPN\", callback_data=\"vpn_menu\")]\n",
        "        ]\n",
        "    )\n",
        "    await message.answer(\"Выбери опцию:\", reply_markup=keyboard)\n",
        "\n",
        "@dp.callback_query(lambda c: c.data == \"vpn_menu\")\n",
        "async def vpn_menu_handler(callback: types.CallbackQuery):\n",
        "    keyboard = InlineKeyboardMarkup(\n",
        "        inline_keyboard=[\n",
        "            [InlineKeyboardButton(text=\"Бесплатный VPN\", callback_data=\"free_vpn\")],\n",
        "            [InlineKeyboardButton(text=\"Назад\", callback_data=\"back_main\")]\n",
        "        ]\n",
        "    )\n",
        "    await callback.message.edit_text(\"Выбери тип VPN:\", reply_markup=keyboard)\n",
        "\n",
        "@dp.callback_query(lambda c: c.data == \"free_vpn\")\n",
        "async def free_vpn_handler(callback: types.CallbackQuery):\n",
        "    link = \"https://raw.githubusercontent.com/igareck/vpn-configs-for-russia/refs/heads/main/BLACK_VLESS_RUS_mobile.txt\"\n",
        "    keyboard = InlineKeyboardMarkup(\n",
        "        inline_keyboard=[\n",
        "            [InlineKeyboardButton(text=\"Скачать конфиг\", url=link)],\n",
        "            [InlineKeyboardButton(text=\"Назад\", callback_data=\"vpn_menu\")]\n",
        "        ]\n",
        "    )\n",
        "    await callback.message.edit_text(\"Вот бесплатный VPN конфиг:\", reply_markup=keyboard)\n",
        "\n",
        "@dp.callback_query(lambda c: c.data == \"back_main\")\n",
        "async def back_handler(callback: types.CallbackQuery):\n",
        "    keyboard = InlineKeyboardMarkup(\n",
        "        inline_keyboard=[\n",
        "            [InlineKeyboardButton(text=\"VPN\", callback_data=\"vpn_menu\")]\n",
        "        ]\n",
        "    )\n",
        "    await callback.message.edit_text(\"Главное меню:\", reply_markup=keyboard)\n",
        "\n",
        "async def main():\n",
        "    await dp.start_polling(bot)\n",
        "\n",
        "if __name__ == \"__main__\":\n",
        "    asyncio.run(main())"
      ]
    }
  ]
}