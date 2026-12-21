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
    sign = "-" if n < 0 else ""
    s = str(abs(n))
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return sign + '\\,'.join(reversed(res))

def bt_dang16_p2_b1_c3_ds6(self):
    t1 = -random.randint(6, 10)
    t2 = t1 + random.choice([2, 3])
    t3 = t1 - random.choice([3, 4])
    t4 = random.randint(2, 6)
    temps = [("Moscow", t1), ("Saint Petersburg", t2), ("Vladivostok", t3), ("Hà Nội", t4)]
    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|}\n"
        "\\hline\n"
        "\\textbf{Thành phố} & \\textbf{Nhiệt độ trung bình} \\\\\n"
        "\\hline\n"
        "Moscow & $%s^\\circ\\text{C}$ \\\\\n"
        "\\hline\n"
        "Saint Petersburg & $%s^\\circ\\text{C}$ \\\\\n"
        "\\hline\n"
        "Vladivostok & $%s^\\circ\\text{C}$ \\\\\n"
        "\\hline\n"
        "Hà Nội & $%s^\\circ\\text{C}$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
    ) % (t1, t2, t3, t4)
    noidungcauhoi = "Nhiệt độ trung bình vào tháng Giêng của bốn thành phố được ghi lại trong bảng sau:\n" + tbl
    list_nb = [
        ("\\True Nhiệt độ của Vladivostok là $%s^\\circ\\text{C}$, nghĩa là $%s^\\circ\\text{C}$ dưới $0^\\circ\\text{C}$" % (t3, -t3),
         "Số âm biểu thị nhiệt độ dưới $0^\\circ\\text{C}$, nên $%s^\\circ\\text{C}$ nghĩa là $%s^\\circ\\text{C}$ dưới $0^\\circ\\text{C}$." % (t3, -t3)),
        ("Thành phố Moscow có nhiệt độ thấp hơn Vladivostok" % (),
         "Sai vì $%s > %s$ nên Moscow ấm hơn Vladivostok." % (t1, t3))
    ]
    list_th = [
        ("\\True Trong bốn thành phố trên, thời tiết ở Vladivostok là lạnh nhất" % (),
         "Sắp xếp nhiệt độ giảm dần: $%s > %s > %s > %s$, nhiệt độ thấp nhất là $%s^\\circ\\text{C}$ tại Vladivostok." % (t4, t2, t1, t3, t3)),
        ("Thứ tự giảm dần về nhiệt độ của ba thành phố ở Nga là: Moscow; Saint Petersburg; Vladivostok" % (),
         "Sai vì $%s > %s > %s$ nên thứ tự giảm dần phải là Saint Petersburg; Moscow; Vladivostok." % (t2, t1, t3))
    ]
    list_vd = [
        ("\\True Nhiệt độ ở Hà Nội cao hơn nhiệt độ ở Moscow đúng $%s^\\circ\\text{C}$" % (t4 - t1),
         "Từ $%s^\\circ\\text{C}$ lên $0^\\circ\\text{C}$ tăng $%s^\\circ\\text{C}$, từ $0^\\circ\\text{C}$ lên $%s^\\circ\\text{C}$ tăng thêm $%s^\\circ\\text{C}$, tổng cộng $%s^\\circ\\text{C}$." % (t1, -t1, t4, t4, t4 - t1)),
        ("Có đúng $2$ thành phố trong bảng có nhiệt độ dưới $0^\\circ\\text{C}$" % (),
         "Sai vì cả ba thành phố Saint Petersburg, Moscow và Vladivostok đều có nhiệt độ âm ($3$ thành phố)." % ())
    ]
    list_vdc = [
        ("\\True Chênh lệch nhiệt độ giữa thành phố ấm nhất và thành phố lạnh nhất trong bảng là $%s^\\circ\\text{C}$" % (t4 - t3),
         "Thành phố ấm nhất là Hà Nội ($%s^\\circ\\text{C}$), lạnh nhất là Vladivostok ($%s^\\circ\\text{C}$), chênh lệch $%s + %s = %s^\\circ\\text{C}$." % (t4, t3, t4, -t3, t4 - t3)),
        ("Nếu nhiệt độ ở Saint Petersburg giảm thêm $2^\\circ\\text{C}$ thì nhiệt độ mới là $%s^\\circ\\text{C}$" % (t2 + 2),
         "Sai vì giảm đi $2^\\circ\\text{C}$ (lạnh hơn) thì nhiệt độ mới phải là $%s^\\circ\\text{C}$." % (t2 - 2))
    ]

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
