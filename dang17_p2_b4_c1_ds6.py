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

def bt_dang17_p2_b4_c1_ds6(self):
    y2019 = random.randint(680, 750) * 1000 + random.randint(1, 9) * 100
    giam = random.randint(12, 25) * 1000 + random.randint(1, 9) * 100
    y2018 = y2019 + giam
    tong_2nam = y2018 + y2019
    noidungcauhoi = "Diện tích gieo trồng một loại cây nông nghiệp năm 2019 của vùng A ước tính đạt $%s\\text{ ha}$, giảm $%s\\text{ ha}$ so với năm 2018. Xét tính đúng, sai của các khẳng định sau:" % (fmt_int_space(y2019), fmt_int_space(giam))

    list_nb_da_1 = [
        "\\True Diện tích năm 2019 giảm so với năm 2018 nghĩa là diện tích năm 2018 nhiều hơn năm 2019 đúng $%s\\text{ ha}$" % fmt_int_space(giam),
        "Để tính diện tích năm 2018, ta phải thực hiện phép trừ $%s - %s$" % (fmt_int_space(y2019), fmt_int_space(giam)),
    ]
    loigiai_nb_1 = "Năm 2019 giảm $%s\\text{ ha}$ so với năm 2018 nên năm 2018 lớn hơn năm 2019 là $%s\\text{ ha}$, ta dùng phép cộng." % (fmt_int_space(giam), fmt_int_space(giam))

    list_th_da_1 = [
        "\\True Diện tích gieo trồng năm 2018 của vùng A là $%s\\text{ ha}$" % fmt_int_space(y2018),
        "Diện tích gieo trồng năm 2018 của vùng A là $%s\\text{ ha}$" % fmt_int_space(y2019 - giam),
    ]
    loigiai_th_1 = "Diện tích năm 2018 là: $%s + %s = %s\\text{ (ha)}$." % (fmt_int_space(y2019), fmt_int_space(giam), fmt_int_space(y2018))

    list_vd_da_1 = [
        "\\True Tổng diện tích gieo trồng của vùng A trong cả hai năm 2018 và 2019 là $%s\\text{ ha}$" % fmt_int_space(tong_2nam),
        "Tổng diện tích gieo trồng của vùng A trong cả hai năm 2018 và 2019 nhỏ hơn $%s\\text{ ha}$" % fmt_int_space(tong_2nam - 10000),
    ]
    loigiai_vd_1 = "Tổng diện tích cả hai năm là: $%s + %s = %s\\text{ (ha)}$." % (fmt_int_space(y2018), fmt_int_space(y2019), fmt_int_space(tong_2nam))

    target = 1500000
    if tong_2nam >= target:
        list_vdc_da_1 = [
            "\\True Tổng diện tích hai năm 2018 và 2019 vượt mốc $1\\,500\\,000\\text{ ha}$ là $%s\\text{ ha}$" % fmt_int_space(tong_2nam - target),
            "Tổng diện tích hai năm 2018 và 2019 chưa đạt tới $1\\,500\\,000\\text{ ha}$",
        ]
        loigiai_vdc_1 = "Vì $%s \\ge 1\\,500\\,000$ và $%s - 1\\,500\\,000 = %s$ nên tổng diện tích vượt mốc $%s\\text{ ha}$." % (fmt_int_space(tong_2nam), fmt_int_space(tong_2nam), fmt_int_space(tong_2nam - target), fmt_int_space(tong_2nam - target))
    else:
        list_vdc_da_1 = [
            "\\True Tổng diện tích hai năm 2018 và 2019 còn thiếu $%s\\text{ ha}$ mới đạt mốc $1\\,500\\,000\\text{ ha}$" % fmt_int_space(target - tong_2nam),
            "Tổng diện tích hai năm 2018 và 2019 vượt quá $1\\,500\\,000\\text{ ha}$",
        ]
        loigiai_vdc_1 = "Vì $%s < 1\\,500\\,000$ nên còn thiếu $1\\,500\\,000 - %s = %s\\text{ ha}$." % (fmt_int_space(tong_2nam), fmt_int_space(tong_2nam), fmt_int_space(target - tong_2nam))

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
