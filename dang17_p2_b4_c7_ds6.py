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


def _fmt_dec(val):
    if isinstance(val, Fraction):
        d = Decimal(val.numerator) / Decimal(val.denominator)
    elif isinstance(val, Decimal):
        d = val
    else:
        d = Decimal(str(val))
    s = format(d, 'f')
    if '.' in s:
        ip, fp = s.split('.')
        fp = fp.rstrip('0')
        s = ip + '.' + fp if fp else ip
    if s == '-0':
        s = '0'
    neg = s.startswith('-')
    body = s[1:] if neg else s
    if '.' in body:
        ip, fp = body.split('.')
    else:
        ip, fp = body, ''
    if len(ip) >= 4:
        ip = '{:,}'.format(int(ip)).replace(',', '\\,')
    return ('-' if neg else '') + ip + (',' + fp if fp else '')


def _round_dec(d, q_str):
    q = Decimal(q_str)
    neg = d < 0
    r = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if r == 0:
        return Decimal('0')
    return -r if neg else r


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return _fmt_dec(Decimal(f.numerator))
    if f.numerator < 0:
        return '-\\dfrac{%d}{%d}' % (-f.numerator, f.denominator)
    return '\\dfrac{%d}{%d}' % (f.numerator, f.denominator)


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

def bt_dang17_p2_b4_c7_ds6(self):
    # Dạng 17 (Thực tế): Khuyến mại giảm giá, lợi nhuận bán hàng và thuế VAT (Ví dụ 3, Bài 7.19, 7.24, 7.30 B31)
    cost = Decimal(random.choice([400, 500, 600, 800]))
    listed = Decimal(random.choice([600, 750, 900, 1200]))
    while listed <= cost + Decimal(100):
        listed += Decimal(200)
    disc_pct = Decimal(random.choice([10, 15, 20]))
    disc_amt = (listed * disc_pct) / Decimal(100)
    sell_price = listed - disc_amt
    profit = sell_price - cost
    profit_pct = (profit * Decimal(100)) / cost

    scost, slist, sdisc, sdisc_amt, ssell = _fmt_dec(cost), _fmt_dec(listed), _fmt_dec(disc_pct), _fmt_dec(disc_amt), _fmt_dec(sell_price)
    noidungcauhoi = ('Một cửa hàng nhập một sản phẩm với giá vốn $%s$ nghìn đồng và niêm yết giá bán là $%s$ nghìn đồng. Nhân dịp khuyến mại, cửa hàng giảm giá $%s\\%%$ so với giá niêm yết. Xét tính đúng, sai của các khẳng định sau:' % (scost, slist, sdisc))
    p1 = [
        ('\\True Khi mua sản phẩm trong dịp khuyến mại, khách hàng được giảm $%s$ nghìn đồng' % sdisc_amt,
         'Đúng. Số tiền được giảm là $%s \\cdot \\dfrac{%s}{100} = %s$ (nghìn đồng).' % (slist, sdisc, sdisc_amt)),
        ('Khi mua sản phẩm trong dịp khuyến mại, khách hàng được giảm $%s$ nghìn đồng' % _fmt_dec(disc_amt + Decimal(15)),
         'Sai. Số tiền được giảm là $%s$ nghìn đồng.' % sdisc_amt)
    ]
    p2 = [
        ('\\True Giá bán thực tế của sản phẩm sau khi giảm giá là $%s$ nghìn đồng' % ssell,
         'Đúng. Giá bán sau khuyến mại là $%s - %s = %s$ (nghìn đồng).' % (slist, sdisc_amt, ssell)),
        ('Giá bán thực tế của sản phẩm sau khi giảm giá là $%s$ nghìn đồng' % _fmt_dec(listed - disc_pct),
         'Sai. Phải trừ đi $%s\\%%$ của $%s$, được $%s$ nghìn đồng.' % (sdisc, slist, ssell))
    ]
    if profit > 0:
        p3 = [
            ('\\True Cửa hàng vẫn thu được lợi nhuận là $%s$ nghìn đồng, chiếm $%s\\%%$ giá vốn' % (_fmt_dec(profit), _fmt_dec(profit_pct)),
             'Đúng. Lợi nhuận bằng $%s - %s = %s$ (nghìn đồng), tỉ số phần trăm so với giá vốn là $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (ssell, scost, _fmt_dec(profit), _fmt_dec(profit), scost, _fmt_dec(profit_pct))),
            ('Sau khi giảm giá, cửa hàng bị lỗ vốn so với giá nhập ban đầu',
             'Sai. Giá bán $%s$ nghìn đồng $> %s$ nghìn đồng giá vốn nên cửa hàng vẫn có lãi $%s$ nghìn đồng.' % (ssell, scost, _fmt_dec(profit)))
        ]
    else:
        p3 = [
            ('\\True Cửa hàng bị lỗ (hoặc hòa vốn) vì giá bán $%s$ nghìn đồng không vượt quá giá vốn $%s$ nghìn đồng' % (ssell, scost),
             'Đúng. Vì $%s \\le %s$.' % (ssell, scost)),
            ('Cửa hàng thu được lợi nhuận trên $20\\%$ giá vốn',
             'Sai. Giá bán không lớn hơn giá vốn nên không có lãi.')
        ]
    vat = (sell_price * Decimal(10)) / Decimal(100)
    total_vat = sell_price + vat
    p4 = [
        ('\\True Nếu khách hàng phải trả thêm $10\\%%$ thuế VAT tính trên giá sau giảm thì tổng tiền thanh toán là $%s$ nghìn đồng' % _fmt_dec(total_vat),
         'Đúng. Tổng tiền thanh toán gồm VAT $10\\%%$ là $%s + %s \\cdot \\dfrac{10}{100} = %s$ (nghìn đồng).' % (ssell, ssell, _fmt_dec(total_vat))),
        ('Nếu tính thêm $10\\%$ thuế VAT thì khách hàng chỉ phải trả thêm $10$ nghìn đồng',
         'Sai. Tiền thuế VAT là $10\\%%$ của $%s$ nghìn đồng, tức bằng $%s$ nghìn đồng.' % (ssell, _fmt_dec(vat)))
    ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
