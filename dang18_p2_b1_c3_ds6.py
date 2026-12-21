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

def bt_dang18_p2_b1_c3_ds6(self):
    gd1 = random.choice([160000, 250000, 320000])
    gd2 = -random.choice([400000, 500000, 650000])
    init_bal = random.choice([1200000, 1500000, 2000000])
    bal1 = init_bal + gd1
    bal2 = bal1 + gd2
    noidungcauhoi = "Tài khoản ngân hàng của bác An ban đầu có số dư là $%s$ đồng. Trong ngày, bác nhận được hai tin nhắn biến động số dư liên tiếp: Giao dịch 1: $+%s$ đồng; Giao dịch 2: $-%s$ đồng." % (fmt_int_space(init_bal), fmt_int_space(gd1), fmt_int_space(-gd2))
    list_nb = [
        ("\\True Giao dịch $+%s$ đồng cho biết tài khoản của bác An vừa nhận thêm $%s$ đồng" % (fmt_int_space(gd1), fmt_int_space(gd1)),
         "Số dương trong biến động số dư biểu thị số tiền được cộng vào (nhận thêm) tài khoản."),
        ("Giao dịch $-%s$ đồng có nghĩa là bác An được ngân hàng tặng thêm $%s$ đồng" % (fmt_int_space(-gd2), fmt_int_space(-gd2)),
         "Sai vì dấu \"-\" biểu thị số tiền bị trừ đi (rút ra hoặc thanh toán) khỏi tài khoản.")
    ]
    list_th = [
        ("\\True Sau giao dịch thứ nhất, số dư trong tài khoản của bác An là $%s$ đồng" % fmt_int_space(bal1),
         "Số dư mới sau khi nhận thêm là $%s + %s = %s$ đồng." % (fmt_int_space(init_bal), fmt_int_space(gd1), fmt_int_space(bal1))),
        ("So sánh hai mức biến động, $+%s < -%s$" % (fmt_int_space(gd1), fmt_int_space(-gd2)),
         "Sai vì mọi số nguyên dương đều lớn hơn mọi số nguyên âm, tức là $+%s > -%s$." % (fmt_int_space(gd1), fmt_int_space(-gd2)))
    ]
    list_vd = [
        ("\\True Sau cả hai giao dịch trong ngày, số dư cuối cùng của tài khoản là $%s$ đồng" % fmt_int_space(bal2),
         "Sau giao dịch 2 (trừ đi $%s$ đồng), số dư còn lại là $%s - %s = %s$ đồng." % (fmt_int_space(-gd2), fmt_int_space(bal1), fmt_int_space(-gd2), fmt_int_space(bal2))),
        ("Sau cả hai giao dịch, tổng số tiền trong tài khoản của bác An tăng thêm so với ban đầu" % (),
         "Sai vì nhận thêm $%s$ đồng nhưng chi ra $%s$ đồng ($%s < %s$) nên tài khoản bị giảm đi." % (fmt_int_space(gd1), fmt_int_space(-gd2), fmt_int_space(gd1), fmt_int_space(-gd2)))
    ]
    list_vdc = [
        ("\\True So với số dư ban đầu, tài khoản của bác An sau hai giao dịch đã giảm $%s$ đồng" % fmt_int_space(init_bal - bal2),
         "Chênh lệch so với ban đầu là $%s - %s = %s$ đồng." % (fmt_int_space(init_bal), fmt_int_space(bal2), fmt_int_space(init_bal - bal2))),
        ("Nếu một bạn học sinh nói \"Mình còn âm $10\\,000$ đồng\", nghĩa là bạn đó đang có $10\\,000$ đồng tiền lãi" % (),
         "Sai vì số tiền âm biểu thị số tiền còn nợ hoặc thiếu $10\\,000$ đồng.")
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
