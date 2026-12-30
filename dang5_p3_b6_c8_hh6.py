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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang5_p3_b6_c8_hh6(self):
    # Chia goc bet 180 theo ti le a:b:c hoac goc vuong 90 theo a:b
    mode = random.choice(['bet3', 'vuong2'])
    if mode == 'bet3':
        r_set = random.choice([(1, 2, 3), (1, 3, 5), (2, 3, 4), (1, 2, 6), (2, 3, 5)])
        a, b, c = r_set
        unit = 180 // (a + b + c)
        g_small, g_mid, g_big = a * unit, b * unit, c * unit
        ask = random.choice(['big', 'small', 'diff'])
        if ask == 'big':
            kq_str = str(g_big)
            ask_txt = 'góc lớn nhất trong ba góc có số đo bằng bao nhiêu độ'
            end_txt = 'Vậy góc lớn nhất bằng $%d^\\circ$ (đáp án: $%d$).' % (g_big, g_big)
        elif ask == 'small':
            kq_str = str(g_small)
            ask_txt = 'góc nhỏ nhất trong ba góc có số đo bằng bao nhiêu độ'
            end_txt = 'Vậy góc nhỏ nhất bằng $%d^\\circ$ (đáp án: $%d$).' % (g_small, g_small)
        else:
            kq_str = str(g_big - g_small)
            ask_txt = 'hiệu giữa góc lớn nhất và góc nhỏ nhất trong ba góc bằng bao nhiêu độ'
            end_txt = 'Hiệu giữa góc lớn nhất và góc nhỏ nhất là $%d^\\circ - %d^\\circ = %d^\\circ$ (đáp án: $%d$).' % (g_big, g_small, g_big - g_small, g_big - g_small)
        noidungcauhoi = ('Một góc bẹt được chia thành ba góc nhỏ hơn có số đo lần lượt tỉ lệ với $%d : %d : %d$. Hỏi %s?' % (a, b, c, ask_txt))
        loigiai = ('Tổng số phần bằng nhau là: $%d + %d + %d = %d$ (phần), ứng với góc bẹt $180^\\circ$.\\\\\nMỗi phần ứng với số đo là: $180^\\circ : %d = %d^\\circ$.\\\\\nSố đo ba góc lần lượt là: $%d^\\circ$, $%d^\\circ$, $%d^\\circ$.\\\\\n%s' % (a, b, c, a + b + c, a + b + c, unit, g_small, g_mid, g_big, end_txt))
    else:
        a, b = random.choice([(1, 2), (2, 3), (1, 4), (1, 5), (2, 7), (4, 5)])
        unit = 90 // (a + b)
        g1, g2 = a * unit, b * unit
        kq_str = str(g2 - g1)
        noidungcauhoi = ('Một góc vuông được chia thành hai góc nhọn có số đo tỉ lệ với $%d : %d$. Tính hiệu số đo (theo đơn vị độ) giữa góc lớn và góc nhỏ.' % (a, b))
        loigiai = ('Tổng số phần bằng nhau là: $%d + %d = %d$ (phần), ứng với góc vuông $90^\\circ$.\\\\\nGiá trị một phần là: $90^\\circ : %d = %d^\\circ$.\\\\\nSố đo hai góc lần lượt là $%d^\\circ$ và $%d^\\circ$. Hiệu số đo là: $%d^\\circ - %d^\\circ = %d^\\circ$.\\\\\nVậy đáp án là $%d$.' % (a, b, a + b, a + b, unit, g1, g2, g2, g1, g2 - g1, g2 - g1))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
