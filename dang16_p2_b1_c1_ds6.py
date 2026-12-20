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

def bt_dang16_p2_b1_c1_ds6(self):
    # Tập hợp D các tháng dương lịch có 30 ngày: tháng 4, 6, 9, 11
    # Tập hợp Q các tháng của một quý: chọn Quý II (4, 5, 6) hoặc Quý III (7, 8, 9) hoặc Quý IV (10, 11, 12)
    quy_cfg = random.choice([
        ('Quý II', 'Tháng 4; Tháng 5; Tháng 6', 'Tháng 4; Tháng 6', '\\text{Tháng } 4; \\text{Tháng } 6', 2),
        ('Quý IV', 'Tháng 10; Tháng 11; Tháng 12', 'Tháng 11', '\\text{Tháng } 11', 1),
    ])
    ten_quy, s_Q, s_chung, s_chung_tex, cnt_chung = quy_cfg

    noidungcauhoi = ('Trong năm dương lịch, gọi $D$ là tập hợp tên các tháng có đúng $30$ ngày và $Q$ là tập hợp tên các tháng thuộc %s (%s). Xét tính đúng sai của các phát biểu sau:' % (ten_quy, s_Q.replace('; ', ', ')))

    list_nb_da_1 = [
        '\\True $\\text{Tháng } 4 \\in D$ và $\\text{Tháng } 2 \\notin D$',
        '$\\text{Tháng } 7 \\in D$ và $\\text{Tháng } 6 \\in D$',
    ]
    loigiai_nb_1 = ('Trong năm dương lịch, Tháng $4$ có $30$ ngày nên thuộc $D$; Tháng $2$ chỉ có $28$ hoặc $29$ ngày (Tháng $7$ có $31$ ngày) nên không thuộc $D$.')

    list_th_da_1 = [
        '\\True Tập hợp $D = \\{\\text{Tháng } 4; \\text{Tháng } 6; \\text{Tháng } 9; \\text{Tháng } 11\\}$ có $4$ phần tử',
        'Tập hợp $D$ có $5$ phần tử',
    ]
    loigiai_th_1 = ('Các tháng dương lịch có đúng $30$ ngày gồm Tháng $4$, Tháng $6$, Tháng $9$ và Tháng $11$, nên tập hợp $D$ có đúng $4$ phần tử.')

    list_vd_da_1 = [
        '\\True Tập hợp các phần tử chung của $D$ và $Q$ là $D \\cap Q = \\{%s\\}$' % s_chung_tex,
        'Hai tập hợp $D$ và $Q$ không có phần tử chung nào',
    ]
    loigiai_vd_1 = ('So sánh $D$ với tập các tháng của %s (%s), các tháng vừa thuộc $D$ vừa thuộc $Q$ là %s (gồm $%s$ tháng).' % (ten_quy, s_Q.replace('; ', ', '), s_chung.replace('; ', ', '), cnt_chung))

    list_vdc_da_1 = [
        '\\True Số lượng các tháng trong năm có $31$ ngày nhiều hơn số phần tử của tập $D$ là $3$ tháng',
        'Trong một năm dương lịch, số tháng có $31$ ngày bằng số tháng có $30$ ngày',
    ]
    loigiai_vdc_1 = ('Một năm có $12$ tháng: gồm $4$ tháng có $30$ ngày, $1$ tháng có $28$ (hoặc $29$) ngày là Tháng $2$, còn lại $7$ tháng có $31$ ngày ($1, 3, 5, 7, 8, 10, 12$). Vậy số tháng có $31$ ngày nhiều hơn là $7 - 4 = 3$ tháng.')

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
