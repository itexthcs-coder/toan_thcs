import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang1_p2_b2_c2_ds6(self):
    n_both = random.randint(120, 290) * 10
    n_only2 = random.randint(120, 290) * 10 + random.choice([2, 4, 6, 8])
    n_only5 = random.randint(120, 290) * 10 + 5
    n_none = random.randint(120, 290) * 10 + random.choice([1, 3, 7, 9])

    s_both = fmt_int_space(n_both)
    s_only2 = fmt_int_space(n_only2)
    s_only5 = fmt_int_space(n_only5)
    s_none = fmt_int_space(n_none)

    noidungcauhoi = "Cho bốn số tự nhiên sau: $%s$; $%s$; $%s$; $%s$." % (s_only2, s_both, s_only5, s_none)
    list_nb = [
        ("\\True Các số chia hết cho $2$ trong bốn số trên là $%s$ và $%s$" % (s_only2, s_both),
         "Số $%s$ (tận cùng $%s$) và số $%s$ (tận cùng $0$) đều chia hết cho $2$." % (s_only2, n_only2 % 10, s_both)),
        ("Cả ba số $%s; %s; %s$ đều chia hết cho $2$" % (s_only2, s_both, s_only5),
         "Sai vì $%s$ có chữ số tận cùng là $5$ (chữ số lẻ) nên không chia hết cho $2$." % (s_only5))
    ]
    list_th = [
        ("\\True Các số chia hết cho $5$ trong bốn số trên là $%s$ và $%s$" % (s_both, s_only5),
         "Các số có chữ số tận cùng là $0$ hoặc $5$ là $%s$ và $%s$ nên chia hết cho $5$." % (s_both, s_only5)),
        ("Chỉ có duy nhất một số chia hết cho $5$ trong bốn số đã cho",
         "Sai vì có hai số chia hết cho $5$ là $%s$ (tận cùng $0$) và $%s$ (tận cùng $5$)." % (s_both, s_only5))
    ]
    list_vd = [
        ("\\True Số chia hết cho cả $2$ và $5$ trong bốn số trên là $%s$" % (s_both),
         "Số chia hết cho cả $2$ và $5$ có tận cùng bằng $0$, tức là số $%s$." % (s_both)),
        ("Số $%s$ chia hết cho $5$ nhưng không chia hết cho $2$" % (s_none),
         "Sai vì $%s$ tận cùng là $%s$ nên không chia hết cho cả $2$ và $5$." % (s_none, n_none % 10))
    ]
    list_vdc = [
        ("\\True Hiệu $%s - %s$ chia hết cho $2$ nhưng không chia hết cho $5$" % (s_both, s_only2) if n_both > n_only2 else "\\True Hiệu $%s - %s$ chia hết cho $2$ nhưng không chia hết cho $5$" % (s_only2, s_both),
         "Vì cả $%s$ và $%s$ đều chia hết cho $2$ nên hiệu chia hết cho $2$; còn một số tận cùng $0$ và một số tận cùng $%s$ nên hiệu không chia hết cho $5$." % (s_both, s_only2, n_only2 % 10)),
        ("Tổng của bốn số đã cho chia hết cho $5$",
         "Sai vì $%s \\vdots 5$, $%s \\vdots 5$, còn tổng $%s + %s$ có tận cùng $%s$ (không chia hết cho $5$)." % (s_both, s_only5, s_only2, s_none, (n_only2 + n_none) % 10) if (n_only2 + n_none) % 5 != 0 else "Sai vì trong bốn số có cả số chia hết cho $5$ và không chia hết cho $5$ (hoặc kiểm tra tổng chữ số tận cùng).")
    ]
    # Guarantee (n_only2 + n_none) % 5 != 0 cleanly so false statement in list_vdc is ALWAYS false!
    if (n_only2 + n_none) % 5 == 0:
        n_none = (n_none // 10) * 10 + ((n_none % 10 + 2) % 10)
        if n_none % 2 == 0 or n_none % 5 == 0:
            n_none = (n_none // 10) * 10 + 1
        while (n_only2 + n_none) % 5 == 0:
            n_none = (n_none // 10) * 10 + random.choice([1, 3, 7, 9])
        s_none = fmt_int_space(n_none)
        noidungcauhoi = "Cho bốn số tự nhiên sau: $%s$; $%s$; $%s$; $%s$." % (s_only2, s_both, s_only5, s_none)
        list_vd = [
            ("\\True Số chia hết cho cả $2$ và $5$ trong bốn số trên là $%s$" % (s_both),
             "Số chia hết cho cả $2$ và $5$ có tận cùng bằng $0$, tức là số $%s$." % (s_both)),
            ("Số $%s$ chia hết cho $5$ nhưng không chia hết cho $2$" % (s_none),
             "Sai vì $%s$ tận cùng là $%s$ nên không chia hết cho cả $2$ và $5$." % (s_none, n_none % 10))
        ]
        list_vdc[1] = (
            "Tổng của bốn số đã cho chia hết cho $5$",
            "Sai vì tổng bốn số có chữ số tận cùng là $%s$, khác $0$ và $5$ nên không chia hết cho $5$." % ((n_only2 + n_both + n_only5 + n_none) % 10)
        )
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n'
    )
    return content
