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

def bt_dang8_p2_b2_c2_ds6(self):
    # Choose 3 digits: {0, odd_d, even_d} like {0, 3, 4} or {0, 5, 4}
    # If odd_d == 5, divisible by 5 gives both ending in 0 and ending in 5!
    even_d = random.choice([2, 4, 6, 8])
    digs = [0, even_d, 5]
    from itertools import permutations
    all_3 = sorted([p[0] * 100 + p[1] * 10 + p[2] for p in permutations(digs) if p[0] != 0])
    div2 = [x for x in all_3 if x % 2 == 0]
    div5 = [x for x in all_3 if x % 5 == 0]
    div25 = [x for x in all_3 if x % 10 == 0]

    noidungcauhoi = "Dùng cả ba chữ số $0$; $%s$; $5$ để viết các số tự nhiên có ba chữ số khác nhau." % (even_d)
    list_nb = [
        ("\\True Có thể viết được tất cả $4$ số tự nhiên có ba chữ số khác nhau từ ba chữ số trên",
         "Vì chữ số hàng trăm khác $0$ nên các số lập được là: $%s$ (gồm $4$ số)." % ("; ".join(str(x) for x in all_3))),
        ("Có thể viết được $6$ số có ba chữ số khác nhau từ ba chữ số $0$; $%s$; $5$" % (even_d),
         "Sai vì chữ số $0$ không thể đứng ở hàng trăm, chỉ viết được $4$ số." )
    ]
    list_th = [
        ("\\True Các số có ba chữ số khác nhau chia hết cho $2$ lập được là $%s$" % ("; ".join(str(x) for x in div2)),
         "Các số chia hết cho $2$ có tận cùng là $0$ hoặc $%s$, gồm $%s$ ($3$ số)." % (even_d, "; ".join(str(x) for x in div2))),
        ("Chỉ lập được $2$ số có ba chữ số khác nhau chia hết cho $2$",
         "Sai vì lập được $3$ số chia hết cho $2$ là $%s$." % ("; ".join(str(x) for x in div2)))
    ]
    list_vd = [
        ("\\True Các số có ba chữ số khác nhau chia hết cho $5$ lập được là $%s$" % ("; ".join(str(x) for x in div5)),
         "Các số chia hết cho $5$ có tận cùng là $0$ hoặc $5$, gồm $%s$ ($3$ số)." % ("; ".join(str(x) for x in div5))),
        ("Số $%s$ không chia hết cho $5$" % (div5[0]),
         "Sai vì $%s$ tận cùng là $%s$ nên chia hết cho $5$." % (div5[0], div5[0] % 10))
    ]
    div3_cnt = len([x for x in all_3 if x % 3 == 0])
    if (even_d + 5) % 3 == 0:
        list_vdc = [
            ("\\True Mọi số có ba chữ số khác nhau lập từ ba chữ số trên đều chia hết cho $3$",
             "Tổng ba chữ số là $0 + %s + 5 = %s \\vdots 3$, nên mọi số lập được đều chia hết cho $3$." % (even_d, even_d + 5)),
            ("Trong các số lập được, có $2$ số chia hết cho cả $2$ và $5$",
             "Sai vì có $%s$ số tận cùng là $0$ ($%s$), nên chỉ có $2$? Chú ý $%s$!" )
        ]
        # Wait: div25 actually HAS 2 numbers (5x0 and x50)! So "có 2 số" would be TRUE! Fix false statement!
        list_vdc[1] = (
            "Không có số nào trong các số lập được chia hết cho $3$",
            "Sai vì tổng các chữ số bằng $0 + %s + 5 = %s \\vdots 3$." % (even_d, even_d + 5)
        )
    else:
        list_vdc = [
            ("\\True Không có số nào lập từ ba chữ số $0$; $%s$; $5$ chia hết cho $3$" % (even_d),
             "Tổng ba chữ số là $0 + %s + 5 = %s \\not\\vdots 3$ nên không số nào chia hết cho $3$." % (even_d, even_d + 5)),
            ("Có ít nhất một số lập từ ba chữ số trên chia hết cho $9$",
             "Sai vì tổng các chữ số là $%s \\not\\vdots 9$." % (even_d + 5))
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
