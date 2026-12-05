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

def bt_dang18_p4_b1_c2_ds7(self):
    # Dạng 18: Ứng dụng trong quy đổi tỉ giá ngoại tệ
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ty_gia = 27000
        so_nghin = random.choice([i for i in range(400, 950, 50) if i % 27 != 0])
        vnd_total = so_nghin * 1000
        
        f_eur = Rational(vnd_total, ty_gia)
        tu_e = f_eur.p
        mau_e = f_eur.q
        ng_e = tu_e // mau_e
        du_e = tu_e % mau_e
        if mau_e == 27:
            ck_e = '%03d' % (du_e * 37)
        elif mau_e == 9:
            ck_e = '%s' % du_e
        else:
            ck_e = '%s' % (du_e * 3)
        eur_tp_str = '%s,(%s)' % (ng_e, ck_e)
        
        val_eur = Decimal(vnd_total) / Decimal(ty_gia)
        eur_rt = val_eur.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        noidungcauhoi = ("""Tỉ giá niêm yết tại một ngân hàng là $1\\text{ Euro} = %s\\text{ đồng}$. Một khách du lịch muốn đổi $%s\\text{ đồng}$ sang tiền Euro.\\\\*
\\begin{enumEX}[a)]{1}
\\item Hãy biểu diễn số tiền Euro khách du lịch nhận được dưới dạng phân số tối giản và số thập phân vô hạn tuần hoàn.
\\item Trong giao dịch thẻ quốc tế, ngân hàng làm tròn số tiền ngoại tệ với độ chính xác $0,005\\text{ Euro}$. Hỏi tài khoản của khách hàng được ghi nhận bao nhiêu Euro?
\\end{enumEX}""" % (fmt_int_vn(ty_gia), fmt_int_vn(vnd_total)))
        
        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Số tiền Euro khách du lịch nhận được là:
$$\\dfrac{%s}{%s} = %s = %s\\text{ (Euro)}$$
\\item Độ chính xác $0,005\\text{ Euro}$ tương ứng với hàng làm tròn là hàng phần trăm.\\\\*
Làm tròn số $%s$ đến hàng phần trăm, ta được: $%s \\approx %s\\text{ (Euro)}$.\\\\*
Vậy tài khoản của khách hàng được ghi nhận $%s\\text{ Euro}$.
\\end{enumEX}""" % (
            fmt_int_vn(vnd_total), fmt_int_vn(ty_gia), latex(f_eur), eur_tp_str,
            eur_tp_str, eur_tp_str, fmt_vn(eur_rt), fmt_vn(eur_rt)
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
