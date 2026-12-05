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

def bt_dang12_p4_b1_c2_ds7(self):
    # Dạng 12: So sánh kết quả làm tròn theo hai cách
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        int1 = randint(11, 25)
        ck1_a = randint(2, 4)
        ck1_b = randint(6, 9)
        
        int2 = randint(4, 9)
        d2 = randint(1, 4)
        ck2_a = randint(6, 8)
        ck2_b = randint(1, 4)
        
        s_x = '%s,(%s%s)' % (int1, ck1_a, ck1_b)
        s_y = '%s,%s(%s%s)' % (int2, d2, ck2_a, ck2_b)
        
        val_x = Decimal('%s.%s%s%s%s%s%s' % (int1, ck1_a, ck1_b, ck1_a, ck1_b, ck1_a, ck1_b))
        val_y = Decimal('%s.%s%s%s%s%s%s' % (int2, d2, ck2_a, ck2_b, ck2_a, ck2_b, ck2_a))
        
        x_rt = val_x.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        y_rt = val_y.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        tong_c1 = x_rt + y_rt
        
        tong_thuc = val_x + val_y
        tong_c2 = tong_thuc.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        
        if tong_c1 == tong_c2:
            nhan_xet = 'Hai kết quả làm tròn theo hai cách bằng nhau (đều bằng $%s$).' % fmt_vn(tong_c1)
        else:
            chenh = abs(tong_c1 - tong_c2)
            nhan_xet = 'Hai kết quả làm tròn theo hai cách có sự chênh lệch nhau $%s$ đơn vị do sai số tích lũy khi làm tròn từng số hạng trước.' % fmt_vn(chenh)
            
        noidungcauhoi = ("""Cho hai số thập phân vô hạn tuần hoàn $x = %s$ và $y = %s$.\\\\*
\\begin{enumEX}[a)]{1}
\\item Làm tròn $x$ và $y$ với độ chính xác $0,05$ rồi tính tổng hai kết quả vừa làm tròn.
\\item Tính tổng $x + y$ dưới dạng số thập phân rồi làm tròn tổng đó với độ chính xác $0,05$. Nhận xét về hai kết quả thu được ở câu a và câu b.
\\end{enumEX}""" % (s_x, s_y))
        
        loigiai = ("""Độ chính xác $0,05$ tương ứng với hàng làm tròn là hàng phần mười.\\\\*
\\begin{enumEX}[a)]{1}
\\item Ta có $x = %s = %s,%s%s%s%s... \\approx %s$;\\\\*
$y = %s = %s,%s%s%s%s... \\approx %s$.\\\\*
Tổng hai kết quả vừa làm tròn là: $%s + %s = %s$.
\\item Cộng theo từng hàng thập phân của $x$ và $y$, ta được:\\\\*
$x + y = %s,%s%s%s%s... + %s,%s%s%s%s... = %s...$\\\\*
Làm tròn kết quả này đến hàng phần mười (độ chính xác $0,05$), ta được: $x + y \\approx %s$.\\\\*
\\textit{Nhận xét:} %s
\\end{enumEX}""" % (
            s_x, int1, ck1_a, ck1_b, ck1_a, ck1_b, fmt_vn(x_rt),
            s_y, int2, d2, ck2_a, ck2_b, ck2_a, fmt_vn(y_rt),
            fmt_vn(x_rt), fmt_vn(y_rt), fmt_vn(tong_c1),
            int1, ck1_a, ck1_b, ck1_a, ck1_b,
            int2, d2, ck2_a, ck2_b, ck2_a,
            fmt_vn(tong_thuc.quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP)),
            fmt_vn(tong_c2), nhan_xet
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
