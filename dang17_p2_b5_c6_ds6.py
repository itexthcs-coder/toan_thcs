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


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang17_p2_b5_c6_ds6(self):
    # Dạng 17 (Ứng dụng): Bài toán chuẩn bị nguyên liệu nấu ăn theo hai tỉ lệ phân số (6.42 & LT VD3)
    while True:
        f_bean_rice = Fraction(random.choice([2, 3, 4]), random.choice([5, 7]))
        f_bean_meat = Fraction(random.choice([3, 4, 5]), random.choice([2, 3]))
        if f_bean_rice < 1 and f_bean_meat > 1 and f_bean_meat.denominator > 1:
            k = random.choice([20, 30, 40, 50])
            bean = f_bean_rice.numerator * f_bean_meat.numerator * k
            rice = bean / f_bean_rice
            meat = bean / f_bean_meat
            if rice.denominator == 1 and meat.denominator == 1:
                rice, meat = int(rice), int(meat)
                break

    noidungcauhoi = ('Để gói bánh chưng, người ta chuẩn bị gạo nếp, đậu xanh và thịt ba chỉ. Biết khối lượng đậu xanh bằng $%s$ khối lượng gạo nếp và bằng $%s$ khối lượng thịt ba chỉ. Nếu sử dụng $%s\\text{ g}$ đậu xanh thì xét tính đúng, sai của các khẳng định sau:' % (
        _fmt_frac(f_bean_rice), _fmt_frac(f_bean_meat), bean
    ))

    l1 = [
        ('\\True Khối lượng gạo nếp cần dùng là $%s\\text{ g}$' % rice,
         'Đúng. Vì $%s\\text{ g}$ đậu xanh bằng $%s$ lượng gạo nếp nên cần $%s : %s = %s\\text{ g}$ gạo nếp.' % (bean, _fmt_frac(f_bean_rice), bean, _fmt_frac(f_bean_rice), rice)),
        ('Khối lượng gạo nếp cần dùng là $%s\\text{ g}$' % _fmt_frac(bean * f_bean_rice),
         'Sai. Lượng gạo nếp phải tính bằng phép chia $%s : %s = %s\\text{ g}$.' % (bean, _fmt_frac(f_bean_rice), rice))
    ]
    l2 = [
        ('\\True Khối lượng thịt ba chỉ cần dùng là $%s\\text{ g}$' % meat,
         'Đúng. Lượng thịt ba chỉ cần dùng là $%s : %s = %s\\text{ g}$.' % (bean, _fmt_frac(f_bean_meat), meat)),
        ('Khối lượng thịt ba chỉ cần dùng lớn hơn khối lượng đậu xanh',
         'Sai. Vì đậu xanh bằng $%s$ ($> 1$) lượng thịt nên thịt ba chỉ ($%s\\text{ g}$) ít hơn đậu xanh ($%s\\text{ g}$).' % (_fmt_frac(f_bean_meat), meat, bean))
    ]
    tot = rice + bean + meat
    l3 = [
        ('\\True Tổng khối lượng cả ba nguyên liệu trên bằng $%s\\text{ g}$' % tot,
         'Đúng. Tổng khối lượng là $%s + %s + %s = %s\\text{ g}$.' % (rice, bean, meat, tot)),
        ('Khối lượng thịt ba chỉ bằng một nửa khối lượng gạo nếp' if 2 * meat != rice else 'Tổng khối lượng ba nguyên liệu nhỏ hơn 1 kg',
         'Sai. Lượng thịt là $%s\\text{ g}$ còn lượng gạo nếp là $%s\\text{ g}$.' % (meat, rice))
    ]
    l4 = [
        ('\\True Đổi ra kilôgam, tổng khối lượng ba nguyên liệu bằng $%s\\text{ kg}$' % _fmt_frac(Fraction(tot, 1000)),
         'Đúng. $%s\\text{ g} = \\dfrac{%s}{1000} = %s\\text{ kg}$.' % (tot, tot, _fmt_frac(Fraction(tot, 1000)))),
        ('Tỉ số giữa khối lượng thịt ba chỉ và khối lượng gạo nếp là $%s$' % _fmt_frac(f_bean_rice * f_bean_meat),
         'Sai. Tỉ số thịt và gạo nếp là $%s : %s = %s$.' % (meat, rice, _fmt_frac(Fraction(meat, rice))))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])
