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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang10_p2_b1_c9_ds6(self):
    noidungcauhoi = 'Xét tính hợp lí của bốn dãy dữ liệu phân loại toán học sau:'
    p1 = (
        ('\\True Trong dãy "Các phân số tối giản: $\\dfrac{1}{2}; \\dfrac{3}{5}; \\dfrac{6}{9}; \\dfrac{7}{11}$", dữ liệu không hợp lí là $\\dfrac{6}{9}$',
         'Đúng. $\\dfrac{6}{9} = \\dfrac{2}{3}$ chưa tối giản nên không hợp lí.'),
        ('Cả bốn phân số $\\dfrac{1}{2}; \\dfrac{3}{5}; \\dfrac{6}{9}; \\dfrac{7}{11}$ đều tối giản nên dãy hoàn toàn hợp lí',
         'Sai. Phân số $\\dfrac{6}{9}$ rút gọn được cho $3$.'),
    )
    p2 = (
        ('\\True Trong dãy "Các số chẵn lớn hơn $10$: $12; 18; 25; 30$", số $25$ là dữ liệu không hợp lí',
         'Đúng. $25$ là số lẻ nên không thuộc dãy các số chẵn.'),
        ('Trong dãy "Các số chẵn lớn hơn $10$: $12; 18; 25; 30$", dữ liệu không hợp lí là $12$',
         'Sai. $12$ là số chẵn lớn hơn $10$; phần tử sai là $25$.'),
    )
    p3 = (
        ('\\True Dãy "Các góc nhọn: $15^\\circ; 45^\\circ; 89^\\circ; 90^\\circ$" có dữ liệu không hợp lí là $90^\\circ$',
         'Đúng. $90^\\circ$ là góc vuông, không phải góc nhọn.'),
        ('Dãy "Các góc nhọn: $15^\\circ; 45^\\circ; 89^\\circ; 90^\\circ$" không có giá trị nào sai',
         'Sai. Góc $90^\\circ$ là góc vuông.'),
    )
    p4 = (
        ('\\True Dãy "Các hình có trục đối xứng: hình tròn, hình vuông, tam giác đều, hình thang cân" là hợp lí',
         'Đúng. Cả bốn hình phẳng đã nêu đều có ít nhất một trục đối xứng.'),
        ('Trong dãy "hình tròn, hình vuông, tam giác đều, hình thang cân", hình vuông không có trục đối xứng',
         'Sai. Hình vuông có $4$ trục đối xứng nên hoàn toàn hợp lí.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
