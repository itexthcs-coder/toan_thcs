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

def bt_dang17_p2_b1_c6_ds6(self):
    # Dạng 17: Bài toán thực tế chi tiêu tiền thưởng cuộc thi
    tong_nghin = random.choice([200, 240, 300, 360, 400])
    qua_nghin = random.choice([60, 80, 90, 120])
    sach_nghin = random.choice([40, 50, 60, 80])
    while qua_nghin + sach_nghin >= tong_nghin:
        qua_nghin = 80
        sach_nghin = 40
    con_nghin = tong_nghin - qua_nghin - sach_nghin

    f_qua = Fraction(qua_nghin, tong_nghin)
    f_tieuh = Fraction(qua_nghin + sach_nghin, tong_nghin)
    f_con = Fraction(con_nghin, tong_nghin)

    noidungcauhoi = ('Bạn Hà Linh tham gia một cuộc thi sáng tác và nhận được phần thưởng là $%s$ nghìn đồng. Bạn dùng $%s$ nghìn đồng mua một món quà tặng mẹ và $%s$ nghìn đồng mua sách học tập, số tiền còn lại bạn bỏ vào heo đất tiết kiệm. Xét tính đúng, sai của các khẳng định sau:' % (tong_nghin, qua_nghin, sach_nghin))

    l1 = [
        ('\\True Số tiền Hà Linh dùng mua quà tặng mẹ chiếm $\\dfrac{%s}{%s}$ số tiền được thưởng' % (f_qua.numerator, f_qua.denominator),
         'Đúng. Tỉ số phần tiền mua quà so với tiền thưởng là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (rút gọn cho $%s$).' % (qua_nghin, tong_nghin, f_qua.numerator, f_qua.denominator, math.gcd(qua_nghin, tong_nghin))),
        ('Số tiền mua quà tặng mẹ chiếm $\\dfrac{%s}{%s}$ số tiền được thưởng' % (f_qua.denominator, f_qua.numerator),
         'Sai. Phần tiền mua quà là $%s$ nghìn đồng trên tổng $%s$ nghìn đồng nên phải bằng $\\dfrac{%s}{%s}$.' % (qua_nghin, tong_nghin, f_qua.numerator, f_qua.denominator))
    ]
    l2 = [
        ('\\True Tổng số tiền bạn đã tiêu (mua quà và mua sách) chiếm $\\dfrac{%s}{%s}$ số tiền thưởng' % (f_tieuh.numerator, f_tieuh.denominator),
         'Đúng. Tổng số tiền bạn đã tiêu là $%s + %s = %s$ (nghìn đồng), chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ số tiền thưởng.' % (qua_nghin, sach_nghin, qua_nghin + sach_nghin, qua_nghin + sach_nghin, tong_nghin, f_tieuh.numerator, f_tieuh.denominator)),
        ('Tổng số tiền bạn đã tiêu chiếm $\\dfrac{%s}{%s}$ số tiền thưởng' % (f_tieuh.numerator + 1, f_tieuh.denominator),
         'Sai. Tổng số tiền đã tiêu là $%s$ nghìn đồng, chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ số tiền thưởng.' % (qua_nghin + sach_nghin, qua_nghin + sach_nghin, tong_nghin, f_tieuh.numerator, f_tieuh.denominator))
    ]
    l3 = [
        ('\\True Số tiền bỏ vào heo đất tiết kiệm bằng $%s$ nghìn đồng và chiếm $\\dfrac{%s}{%s}$ số tiền thưởng' % (con_nghin, f_con.numerator, f_con.denominator),
         'Đúng. Số tiền tiết kiệm là $%s - %s = %s$ (nghìn đồng), chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ số tiền thưởng.' % (tong_nghin, qua_nghin + sach_nghin, con_nghin, con_nghin, tong_nghin, f_con.numerator, f_con.denominator)),
        ('Số tiền bỏ vào heo đất tiết kiệm ít hơn $100$ nghìn đồng' if con_nghin >= 100 else 'Số tiền bỏ vào heo đất tiết kiệm lớn hơn một nửa số tiền thưởng',
         'Sai. Số tiền tiết kiệm thực tế là $%s$ nghìn đồng.' % (con_nghin))
    ]
    f_sach_qua = Fraction(sach_nghin, qua_nghin)
    l4 = [
        ('\\True Số tiền mua sách bằng $\\dfrac{%s}{%s}$ số tiền mua quà tặng mẹ' % (f_sach_qua.numerator, f_sach_qua.denominator),
         'Đúng. Số tiền mua sách so với số tiền mua quà là $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (sach_nghin, qua_nghin, f_sach_qua.numerator, f_sach_qua.denominator)),
        ('Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ không thể rút gọn thêm được nữa' % (qua_nghin, tong_nghin, sach_nghin, tong_nghin),
         'Sai. Cả hai phân số này đều có tử và mẫu cùng chia hết cho $10$ (hoặc ước lớn hơn) nên đều rút gọn được.')
    ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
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
    return content
