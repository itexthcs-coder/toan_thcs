# -*- coding: utf-8 -*-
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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.10f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, sp.Rational):
        if val.q == 1:
            return str(val.p)
        if val < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.p), val.q)
        return '\\dfrac{%s}{%s}' % (val.p, val.q)
    return str(val)

def fmt_honso(val):
    p, q = val.p, val.q
    if q == 1:
        return str(p)
    sign = '-' if p < 0 else ''
    ap = abs(p)
    whole = ap // q
    rem = ap % q
    if whole == 0:
        return '%s\\dfrac{%s}{%s}' % (sign, rem, q)
    return '%s%s\\dfrac{%s}{%s}' % (sign, whole, rem, q)

def fmt_paren(s):
    if s.startswith('-'):
        return '\\left(%s\\right)' % s
    return s

def bt_dang16_p4_b4_c1_ds7(self):
    # Dạng 16: Bài toán thực tế quản lý tài chính cá nhân (có bảng tổng hợp thu chi)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        von = random.choice([Decimal('1.25'), Decimal('1.5'), Decimal('2.0'), Decimal('2.5')])
        phan_chi1 = random.choice([sp.Rational(2, 5), sp.Rational(1, 5), sp.Rational(3, 5)])
        thuong = random.choice([Decimal('0.45'), Decimal('0.6'), Decimal('0.75'), Decimal('0.9')])
        phan_chi2 = random.choice([sp.Rational(1, 3), sp.Rational(1, 4), sp.Rational(2, 5)])

        r_von = sp.Rational(str(von))
        chi1 = r_von * phan_chi1
        con_tuan1 = r_von - chi1
        co_tuan2 = con_tuan1 + sp.Rational(str(thuong))
        chi2 = co_tuan2 * phan_chi2
        con_lai = co_tuan2 - chi2
        con_lai_nghin = con_lai * 1000

        # Kiểm tra để con_lai_nghin là số nguyên hoặc thập phân đẹp
        while con_lai_nghin.q != 1 and con_lai_nghin.q not in [2, 4, 5, 10]:
            von = random.choice([Decimal('1.25'), Decimal('1.5'), Decimal('2.0'), Decimal('2.5')])
            thuong = random.choice([Decimal('0.45'), Decimal('0.6'), Decimal('0.75'), Decimal('0.9')])
            r_von = sp.Rational(str(von))
            chi1 = r_von * phan_chi1
            con_tuan1 = r_von - chi1
            co_tuan2 = con_tuan1 + sp.Rational(str(thuong))
            chi2 = co_tuan2 * phan_chi2
            con_lai = co_tuan2 - chi2
            con_lai_nghin = con_lai * 1000

        noidungcauhoi = ('''Đầu tháng, bạn Minh có số dư trong ví tiết kiệm là $%s$ triệu đồng. Biến động thu chi trong hai tuần đầu được tóm tắt ở bảng sau:\\\\
\\begin{center}
\\begin{tabular}{|c|l|l|}
\\hline
\\textbf{Thời điểm} & \\textbf{Nội dung giao dịch} & \\textbf{Mức biến động} \\\\
\\hline
Đầu tháng & Số dư ban đầu & $%s$ triệu đồng \\\\
\\hline
Tuần $1$ & Mua sách tham khảo & Chi hết $%s$ số tiền hiện có \\\\
\\hline
Đầu tuần $2$ & Nhận thưởng học bổng & Thêm $%s$ triệu đồng \\\\
\\hline
Cuối tuần $2$ & Mua quà tặng mẹ & Chi hết $%s$ tổng số tiền đang có lúc đó \\\\
\\hline
\\end{tabular}
\\end{center}
Hỏi cuối tuần thứ hai, bạn Minh còn lại bao nhiêu tiền (tính theo đơn vị nghìn đồng)?'''
                         % (fmt_vn(von), fmt_vn(von), fmt_vn(phan_chi1), fmt_vn(thuong), fmt_vn(phan_chi2)))

        loigiai = ('''Số tiền Minh đã dùng để mua sách tham khảo trong tuần thứ nhất là:\\\\
$$%s \\cdot %s = %s \\text{ (triệu đồng)}.$$\\\\
Số tiền Minh còn lại sau tuần thứ nhất là:\\\\
$$%s - %s = %s \\text{ (triệu đồng)}.$$\\\\
Tổng số tiền Minh có sau khi nhận thưởng học bổng ở đầu tuần thứ hai là:\\\\
$$%s + %s = %s \\text{ (triệu đồng)}.$$\\\\
Số tiền Minh còn lại sau khi mua quà tặng mẹ ở cuối tuần thứ hai là:\\\\
$$%s \\cdot \\left(1 - %s\\right) = %s \\cdot %s = %s \\text{ (triệu đồng)}.$$\\\\
Đổi đơn vị: $%s \\text{ triệu đồng} = %s \\text{ nghìn đồng}$.\\\\
Vậy cuối tuần thứ hai, bạn Minh còn lại $%s$ nghìn đồng.'''
                   % (fmt_vn(von), fmt_vn(phan_chi1), fmt_vn(Decimal(str(float(chi1)))),
                      fmt_vn(von), fmt_vn(Decimal(str(float(chi1)))), fmt_vn(Decimal(str(float(con_tuan1)))),
                      fmt_vn(Decimal(str(float(con_tuan1)))), fmt_vn(thuong), fmt_vn(Decimal(str(float(co_tuan2)))),
                      fmt_vn(Decimal(str(float(co_tuan2)))), fmt_vn(phan_chi2), fmt_vn(Decimal(str(float(co_tuan2)))),
                      fmt_vn(1 - phan_chi2), fmt_vn(Decimal(str(float(con_lai)))),
                      fmt_vn(Decimal(str(float(con_lai)))), fmt_vn(Decimal(str(float(con_lai_nghin)))),
                      fmt_vn(Decimal(str(float(con_lai_nghin))))))

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
