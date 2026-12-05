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
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    return str(val).replace('.', ',')

def fmt_int_vn(n):
    return f"{int(n):,}".replace(',', '.')

def bt_dang17_p4_b1_c2_ds7(self):
    # Dạng 17: Ứng dụng trong tính vận tốc trung bình và ước lượng thời gian di chuyển
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        quang_duong = random.choice([i for i in range(130, 175) if i % 9 != 0])
        f_tg1 = Rational(9, 4)
        f_v = Rational(quang_duong, 1) / f_tg1
        
        tu_v = f_v.p
        mau_v = f_v.q
        ng_v = tu_v // mau_v
        du_v = tu_v % mau_v
        if mau_v == 3:
            du_v = du_v * 3
        v_tp_str = '%s,(%s)' % (ng_v, du_v)
        
        phut_them = random.choice([20, 40, 50])
        f_tg2 = Rational(phut_them, 60)
        f_s2 = f_v * f_tg2
        
        val_s2 = Decimal(f_s2.p) / Decimal(f_s2.q)
        s2_rt = val_s2.quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        s2_gan_dung = val_s2.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        noidungcauhoi = ("""Một ô tô đi quãng đường dài $%s\\text{ km}$ hết $2\\text{ giờ } 15\\text{ phút}$.\\\\*
\\begin{enumEX}[a)]{1}
\\item Tính vận tốc trung bình của ô tô dưới dạng phân số tối giản và viết dưới dạng số thập phân vô hạn tuần hoàn (đơn vị: $\\text{km/h}$).
\\item Nếu ô tô tiếp tục giữ nguyên vận tốc này đi thêm $%s\\text{ phút}$ nữa thì đi được quãng đường bao nhiêu ki-lô-mét (làm tròn kết quả với độ chính xác $0,5\\text{ km}$)?
\\end{enumEX}""" % (quang_duong, phut_them))
        
        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Đổi $2\\text{ giờ } 15\\text{ phút} = 2 + \\dfrac{15}{60} = %s\\text{ (giờ)}$.\\\\*
Vận tốc trung bình của ô tô là:
$$v = %s : %s = %s = %s\\text{ (km/h)}$$
\\item Đổi $%s\\text{ phút} = \\dfrac{%s}{60} = %s\\text{ (giờ)}$.\\\\*
Quãng đường ô tô đi thêm được trong $%s\\text{ phút}$ là:
$$s = %s \\cdot %s = %s \\approx %s...\\text{ (km)}$$
Độ chính xác $0,5\\text{ km}$ tương ứng với hàng làm tròn là hàng đơn vị.\\\\*
Làm tròn kết quả trên đến hàng đơn vị, ta được quãng đường đi thêm xấp xỉ $%s\\text{ km}$.
\\end{enumEX}""" % (
            latex(f_tg1), quang_duong, latex(f_tg1), latex(f_v), v_tp_str,
            phut_them, phut_them, latex(f_tg2), phut_them,
            latex(f_v), latex(f_tg2), latex(f_s2), fmt_vn(s2_gan_dung),
            s2_rt
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
