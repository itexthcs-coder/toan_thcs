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

def bt_dang11_p4_b1_c2_ds7(self):
    # Dạng 11: Tìm khoảng giá trị của số trước khi làm tròn dựa vào độ chính xác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        nguyen = randint(10, 35)
        phan_muoi = randint(1, 8)
        kq_lam_tron = Decimal('%s.%s' % (nguyen, phan_muoi))
        can_duoi = kq_lam_tron - Decimal('0.05')
        can_tren = kq_lam_tron + Decimal('0.05')
        
        s_kq = fmt_vn(kq_lam_tron)
        s_duoi = fmt_vn(can_duoi)
        s_tren = fmt_vn(can_tren)
        
        noidungcauhoi = ("""Một số thập phân $x$ sau khi làm tròn với độ chính xác $0,05$ thì cho kết quả là $%s$. Hãy xác định khoảng giá trị của số $x$ ban đầu (viết dưới dạng bất đẳng thức) và minh họa trên trục số.""" % s_kq)
        
        loigiai = ("""Ta biết khi làm tròn số đến một hàng nào đó, kết quả làm tròn có độ chính xác bằng một nửa đơn vị hàng làm tròn.\\\\*
Vì độ chính xác là $0,05$ nên hàng làm tròn là hàng phần mười (do $0,1 : 2 = 0,05$).\\\\*
Kết quả làm tròn là $%s$ có nghĩa là khoảng cách từ điểm $x$ đến điểm $%s$ trên trục số nhỏ hơn hoặc bằng $0,05$ (theo quy ước làm tròn lên khi chữ số hàng phần trăm bằng $5$).\\\\*
Do đó:
$$%s - 0,05 \\le x < %s + 0,05 \\Leftrightarrow %s \\le x < %s$$
Minh họa khoảng giá trị của $x$ trên trục số:\\\\*
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[line width=1pt, ->] (0,0) -- (8,0);
\\coordinate (A) at (2,0);
\\coordinate (M) at (4,0);
\\coordinate (B) at (6,0);
\\fill (A) circle (1pt) node[below=4pt] {$%s$};
\\fill (M) circle (1pt) node[below=4pt] {$%s$};
\\fill (B) circle (1pt) node[below=4pt] {$%s$};
\\draw[line width=1pt] (2,-0.15) -- (2,0.15);
\\draw[line width=1pt] (6,-0.15) -- (6,0.15);
\\draw[line width=1pt, dashed] (2,0.4) -- (4,0.4) node[midway, above] {$0,05$};
\\draw[line width=1pt, dashed] (4,0.4) -- (6,0.4) node[midway, above] {$0,05$};
\\end{tikzpicture}
\\end{center}
Vậy khoảng giá trị của số $x$ ban đầu là $%s \\le x < %s$.""" % (
            s_kq, s_kq, s_kq, s_kq, s_duoi, s_tren,
            s_duoi, s_kq, s_tren, s_duoi, s_tren
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
