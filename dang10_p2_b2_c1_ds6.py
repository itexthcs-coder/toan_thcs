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

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang10_p2_b2_c1_ds6(self):
    # Quy ước số que tính từ I=1 que, V=2 que, X=2 que:
    # Kiểm tra chính xác cho k=7 que tính (theo Thử thách nhỏ tr.11):
    # I: 1, II: 2, III: 3, IV: 3, V: 2, VI: 3, VII: 4, VIII: 5, IX: 3, X: 2
    # XX (4 que) + III (3 que) = XXIII (23) -> 7 que!
    # XX (4 que) + IV (3 que) = XXIV (24) -> 7 que!
    # XX (4 que) + VI (3 que) = XXVI (26) -> 7 que!
    # XX (4 que) + IX (3 que) = XXIX (29) -> 7 que!
    # X (2 que) + VII (4 que) = XVII (17)? Khoan: 2 + 4 = 6 que!
    # X (2 que) + VIII (5 que) = XVIII (18) -> 7 que!
    # Còn XXX (6 que) + I (1 que) = XXXI (31, nhưng nếu tính mọi số La Mã dùng I, V, X -> 7 que!).
    # Xét riêng trong phạm vi 1..30 với đúng 6 que tính hoặc 7 que tính:
    # Với 6 que tính (<=30): XVI (2+2+1=5? Khoan X=2, V=2, I=1 -> 5 que!). XVII = 2+2+2=6 que! XIX = 2+1+2=5 que! XIV = 2+1+2=5 que!
    # Kiểm tra lại bảng que tính: I (1 que), V (2 que), X (2 que):
    # 1(I):1, 2(II):2, 3(III):3, 4(IV):3, 5(V):2, 6(VI):3, 7(VII):4, 8(VIII):5, 9(IX):3, 10(X):2.
    # 11(XI):3, 12(XII):4, 13(XIII):5, 14(XIV):5, 15(XV):4, 16(XVI):5, 17(XVII):6, 18(XVIII):7, 19(XIX):5, 20(XX):4.
    # 21(XXI):5, 22(XXII):6, 23(XXIII):7, 24(XXIV):7, 25(XXV):6, 26(XXVI):7, 27(XXVII):8, 28(XXVIII):9, 29(XXIX):7, 30(XXX):6.
    mode = random.choice([6, 7])
    if mode == 7:
        noidungcauhoi = ('Biết để xếp mỗi chữ số La Mã bằng que tính thì chữ số $\\text{I}$ cần $1$ que, chữ số $\\text{V}$ cần $2$ que và chữ số $\\text{X}$ cần $2$ que. Với đúng $7$ que tính (xét các số La Mã từ $1$ đến $30$), xét tính đúng sai của các phát biểu sau:')
        list_nb_da_1 = [
            '\\True Có thể xếp được số $\\text{XVIII}$ ($18$) từ đúng $7$ que tính',
            'Để xếp số $\\text{XV}$ ($15$) cần đúng $7$ que tính',
        ]
        loigiai_nb_1 = ('Số $\\text{XVIII}$ gồm $1$ chữ số $\\text{X}$ ($2$ que), $1$ chữ số $\\text{V}$ ($2$ que) và $3$ chữ số $\\text{I}$ ($3$ que), tổng là $2 + 2 + 3 = 7$ que (còn $\\text{XV}$ cần $4$ que).')

        list_th_da_1 = [
            '\\True Có thể xếp được số $\\text{XXIV}$ ($24$) từ đúng $7$ que tính',
            'Số $\\text{XXV}$ ($25$) được xếp từ đúng $7$ que tính',
        ]
        loigiai_th_1 = ('Số $\\text{XXIV}$ có $2$ chữ số $\\text{X}$ ($4$ que), $1$ chữ số $\\text{I}$ ($1$ que) và $1$ chữ số $\\text{V}$ ($2$ que), tổng là $4 + 1 + 2 = 7$ que (còn $\\text{XXV}$ cần $6$ que).')

        list_vd_da_1 = [
            '\\True Cả hai số $\\text{XXIII}$ ($23$) và $\\text{XXIX}$ ($29$) đều xếp được từ đúng $7$ que tính',
            'Không thể xếp được số $\\text{XXIX}$ ($29$) từ $7$ que tính',
        ]
        loigiai_vd_1 = ('Số $\\text{XXIII}$ cần $2 + 2 + 3 = 7$ que; số $\\text{XXIX}$ gồm $3$ chữ số $\\text{X}$ ($6$ que) và $1$ chữ số $\\text{I}$ ($1$ que), tổng cộng $7$ que.')

        list_vdc_da_1 = [
            '\\True Trong phạm vi từ $1$ đến $30$, có tất cả $5$ số La Mã xếp được từ đúng $7$ que tính ($\\text{XVIII, XXIII, XXIV, XXVI, XXIX}$)',
            'Số $\\text{XXVII}$ ($27$) xếp được từ $7$ que tính',
        ]
        loigiai_vdc_1 = ('Các số từ $1$ đến $30$ cần đúng $7$ que tính gồm: $\\text{XVIII}$ ($18$), $\\text{XXIII}$ ($23$), $\\text{XXIV}$ ($24$), $\\text{XXVI}$ ($26$) và $\\text{XXIX}$ ($29$), tất cả là $5$ số (còn $\\text{XXVII}$ cần $8$ que).')
    else:
        noidungcauhoi = ('Biết để xếp mỗi chữ số La Mã bằng que tính thì chữ số $\\text{I}$ cần $1$ que, chữ số $\\text{V}$ cần $2$ que và chữ số $\\text{X}$ cần $2$ que. Với đúng $6$ que tính (xét các số La Mã từ $1$ đến $30$), xét tính đúng sai của các phát biểu sau:')
        list_nb_da_1 = [
            '\\True Có thể xếp được số $\\text{XVII}$ ($17$) từ đúng $6$ que tính',
            'Số $\\text{XVI}$ ($16$) được xếp từ $6$ que tính',
        ]
        loigiai_nb_1 = ('Số $\\text{XVII}$ cần $2 + 2 + 1 + 1 = 6$ que tính; còn $\\text{XVI}$ chỉ cần $2 + 2 + 1 = 5$ que tính.')

        list_th_da_1 = [
            '\\True Số $\\text{XXX}$ ($30$) được xếp từ đúng $6$ que tính',
            'Số $\\text{XX}$ ($20$) được xếp từ $6$ que tính',
        ]
        loigiai_th_1 = ('Số $\\text{XXX}$ gồm $3$ chữ số $\\text{X}$ nên cần $2 \\cdot 3 = 6$ que tính (còn $\\text{XX}$ cần $4$ que).')

        list_vd_da_1 = [
            '\\True Cả hai số $\\text{XXII}$ ($22$) và $\\text{XXV}$ ($25$) đều xếp được từ đúng $6$ que tính',
            'Số $\\text{XXV}$ ($25$) cần $5$ que tính',
        ]
        loigiai_vd_1 = ('Số $\\text{XXII}$ cần $2 + 2 + 1 + 1 = 6$ que; số $\\text{XXV}$ cần $2 + 2 + 2 = 6$ que.')

        list_vdc_da_1 = [
            '\\True Từ $1$ đến $10$, không có số La Mã nào cần dùng đến $6$ que tính',
            'Số $\\text{VIII}$ ($8$) cần dùng đúng $6$ que tính',
        ]
        loigiai_vdc_1 = ('Từ $1$ đến $10$, số dùng nhiều que nhất là $\\text{VIII}$ ($2 + 3 = 5$ que), nên không có số nào cần $6$ que.')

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
