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

def bt_dang18_p2_b7_c1_ds6(self):
    total_area = random.randint(95, 130)
    non_wood = random.randint(25, 35)
    wood_area = total_area - non_wood
    area1 = random.randint(15, 25)
    area2 = wood_area - area1
    p1 = random.choice([320, 350, 380])
    p2 = random.choice([160, 170, 190])
    labor = random.choice([30, 40, 50])
    cost1 = area1 * p1
    cost2 = area2 * p2
    cost_labor = wood_area * labor
    total_cost = cost1 + cost2 + cost_labor

    noidungcauhoi = (
        "Một căn hộ có diện tích $%s$ $\\text{m}^2$. Ngoại trừ bếp và nhà vệ sinh có diện tích $%s$ $\\text{m}^2$, "
        "toàn bộ diện tích sàn còn lại được lát gỗ như sau: $%s$ $\\text{m}^2$ lát bằng gỗ loại $1$ giá $%s$ nghìn đồng/$\\text{m}^2$, "
        "phần còn lại dùng gỗ loại $2$ giá $%s$ nghìn đồng/$\\text{m}^2$. Tiền công lát là $%s$ nghìn đồng/$\\text{m}^2$."
        % (total_area, non_wood, area1, p1, p2, labor)
    )
    list_nb = [
        ("\\True Diện tích sàn cần lát gỗ của căn hộ là $%s$ $\\text{m}^2$" % (wood_area),
         "Diện tích sàn lát gỗ bằng $%s - %s = %s$ ($\\text{m}^2$)." % (total_area, non_wood, wood_area)),
        ("Diện tích sàn lát gỗ loại $2$ là $%s$ $\\text{m}^2$" % (total_area - area1),
         "Sai vì phải trừ cả phần bếp, nhà vệ sinh ($%s$ $\\text{m}^2$) và phần gỗ loại $1$ ($%s$ $\\text{m}^2$), được $%s - %s - %s = %s$ ($\\text{m}^2$)." % (non_wood, area1, total_area, non_wood, area1, area2))
    ]
    list_th = [
        ("\\True Biểu thức tính tổng chi phí (đơn vị: nghìn đồng) là $%s \\cdot %s + (%s - %s - %s) \\cdot %s + (%s - %s) \\cdot %s$" % (area1, p1, total_area, non_wood, area1, p2, total_area, non_wood, labor),
         "Tổng chi phí gồm: tiền gỗ loại $1$ ($%s \\cdot %s$), tiền gỗ loại $2$ ($(%s - %s - %s) \\cdot %s$) và tiền công lát ($(%s - %s) \\cdot %s$)." % (area1, p1, total_area, non_wood, area1, p2, total_area, non_wood, labor)),
        ("Tổng tiền mua gỗ loại $1$ và gỗ loại $2$ (chưa tính công lát) là $%s$ nghìn đồng" % (cost1 + cost2 + 500),
         "Sai vì tiền mua hai loại gỗ là $%s \\cdot %s + %s \\cdot %s = %s + %s = %s$ nghìn đồng." % (area1, p1, area2, p2, cost1, cost2, cost1 + cost2))
    ]
    list_vd = [
        ("\\True Tiền công lát sàn toàn bộ phần gỗ là $%s$ nghìn đồng" % (cost_labor),
         "Tiền công lát là $%s \\cdot %s = %s$ nghìn đồng." % (wood_area, labor, cost_labor)),
        ("Tiền công lát sàn bằng $%s$ nghìn đồng" % (total_area * labor),
         "Sai vì chỉ trả công lát cho $%s$ $\\text{m}^2$ sàn gỗ, tức $%s \\cdot %s = %s$ nghìn đồng." % (wood_area, wood_area, labor, cost_labor))
    ]
    list_vdc = [
        ("\\True Tổng chi phí phải trả để lát sàn căn hộ là $%s$ nghìn đồng" % (total_cost),
         "Tổng chi phí là $%s + %s + %s = %s$ nghìn đồng." % (cost1, cost2, cost_labor, total_cost)),
        ("Tổng chi phí lát sàn nhỏ hơn $%s$ nghìn đồng" % (cost1 + cost2),
         "Sai vì tổng chi phí gồm cả tiền gỗ lẫn tiền công lát là $%s$ nghìn đồng." % (total_cost))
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
