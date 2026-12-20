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
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D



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

def bt_dang19_p2_b5_c1_ds6(self):
    n_gao = random.choice([25, 30, 35, 40])
    m_gao = 50
    n_ngo = random.choice([30, 40, 45])
    m_ngo = 60
    kl_gao = n_gao * m_gao
    kl_ngo = n_ngo * m_ngo
    tong_kl = kl_gao + kl_ngo
    tai_trong = 5000
    noidungcauhoi = "Một xe ô tô tải chở $%s$ bao gạo và $%s$ bao ngô. Biết mỗi bao gạo nặng $%s\\text{ kg}$ và mỗi bao ngô nặng $%s\\text{ kg}$. Xét tính đúng, sai của các phát biểu sau:" % (n_gao, n_ngo, m_gao, m_ngo)

    list_nb_da_1 = [
        "\\True Tổng khối lượng gạo trên xe là $%s\\text{ kg}$" % fmt_int_space(kl_gao),
        "Tổng khối lượng gạo trên xe là $%s\\text{ kg}$" % fmt_int_space(kl_gao + 500),
    ]
    loigiai_nb_1 = "Khối lượng gạo là: $%s \\cdot %s = %s\\text{ (kg)}$." % (n_gao, m_gao, fmt_int_space(kl_gao))

    list_th_da_1 = [
        "\\True Tổng khối lượng ngô trên xe là $%s\\text{ kg}$" % fmt_int_space(kl_ngo),
        "Tổng khối lượng ngô trên xe là $%s\\text{ kg}$" % fmt_int_space(kl_ngo - 600),
    ]
    loigiai_th_1 = "Khối lượng ngô là: $%s \\cdot %s = %s\\text{ (kg)}$." % (n_ngo, m_ngo, fmt_int_space(kl_ngo))

    list_vd_da_1 = [
        "\\True Tổng khối lượng cả gạo và ngô xe đó chở là $%s\\text{ kg}$" % fmt_int_space(tong_kl),
        "Tổng khối lượng cả gạo và ngô xe đó chở nhỏ hơn $3\\,000\\text{ kg}$",
    ]
    loigiai_vd_1 = "Tổng khối lượng hàng hóa trên xe là: $%s + %s = %s\\text{ (kg)}$." % (fmt_int_space(kl_gao), fmt_int_space(kl_ngo), fmt_int_space(tong_kl))

    diff = abs(tai_trong - tong_kl)
    if tong_kl <= tai_trong:
        list_vdc_da_1 = [
            "\\True Nếu tải trọng cho phép của xe là $5\\,000\\text{ kg}$ thì xe vẫn chở được và còn dư $%s\\text{ kg}$ tải trọng" % fmt_int_space(diff),
            "Với tải trọng cho phép là $5\\,000\\text{ kg}$, xe đã bị chở quá tải",
        ]
        loigiai_vdc_1 = "Vì $%s \\le 5\\,000$ nên xe không quá tải và còn dư $5\\,000 - %s = %s\\text{ kg}$." % (fmt_int_space(tong_kl), fmt_int_space(tong_kl), fmt_int_space(diff))
    else:
        list_vdc_da_1 = [
            "\\True Nếu tải trọng cho phép của xe là $5\\,000\\text{ kg}$ thì xe đã chở vượt quá tải trọng $%s\\text{ kg}$" % fmt_int_space(diff),
            "Với tải trọng cho phép là $5\\,000\\text{ kg}$, xe vẫn chưa hết tải trọng",
        ]
        loigiai_vdc_1 = "Vì $%s > 5\\,000$ nên xe vượt tải trọng $%s - 5\\,000 = %s\\text{ kg}$." % (fmt_int_space(tong_kl), fmt_int_space(tong_kl), fmt_int_space(diff))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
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
