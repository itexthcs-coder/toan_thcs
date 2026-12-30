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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang10_p4_b6_c8_hh6(self):
    n, d = random.choice([(4, 35), (5, 30), (5, 25)])
    # n=4, d=35 -> 35(3), 70(2), 105(1) -> 5 nhon, 1 tu -> sum = 3*35 + 2*70 + 1*105 = 350
    # n=5, d=30 -> 30(4), 60(3), 90(2), 120(1) -> 7 nhon, 2 vuong, 1 tu -> sum = 4*30+3*60+2*90+120=600
    # n=5, d=25 -> 25(4), 50(3), 75(2), 100(1) -> 9 nhon, 1 tu -> sum = 100+150+150+100=500
    v = random.choice(['O', 'M', 'A'])
    tot_ang = n * (n - 1) // 2
    nhon_c = 0
    vuong_c = 0
    tu_c = 0
    tot_deg = 0
    lines = []
    for k in range(1, n):
        deg = k * d
        cnt = n - k
        tot_deg += cnt * deg
        if deg < 90:
            nhon_c += cnt
            tp = 'góc nhọn'
        elif deg == 90:
            vuong_c += cnt
            tp = 'góc vuông'
        else:
            tu_c += cnt
            tp = 'góc tù'
        lines.append('- Có $%d$ góc bằng $%d^\\circ$ (%s);' % (cnt, deg, tp))
    noidungcauhoi = (
        'Cho $%d$ tia phân biệt chung gốc $%s$ xếp theo thứ tự từ tia đầu đến tia cuối sao cho hai tia kề nhau bất kì tạo với nhau một góc $%d^\\circ$ (góc tạo bởi tia đầu và tia cuối bằng $%d^\\circ$).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê các loại số đo góc xuất hiện trong hình vẽ, cho biết có bao nhiêu góc nhọn, góc vuông và góc tù.\n'
        '\\item Tính tổng số đo của tất cả $%d$ góc có đỉnh $%s$ tạo thành trên hình.\n'
        '\\end{enumEX}'
    ) % (n, v, d, (n - 1) * d, tot_ang, v)
    sum_terms = ' + '.join(['%d \\cdot %d^\\circ' % (n - k, k * d) for k in range(1, n)])
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Với $%d$ tia chung gốc $%s$, tổng số góc tạo thành là $\\dfrac{%d \\cdot %d}{2} = %d$ (góc), gồm:\\\\\n%s\\\\\n'
        'Vậy trên hình có $%d$ góc nhọn, $%d$ góc vuông và $%d$ góc tù.\n'
        '\\item Tổng số đo của cả $%d$ góc là:\\\\\n$%s = %d^\\circ$.\n'
        '\\end{enumEX}'
    ) % (n, v, n, n - 1, tot_ang, '\\\\\n'.join(lines), nhon_c, vuong_c, tu_c, tot_ang, sum_terms, tot_deg)
    return _p4_wrap(noidungcauhoi, loigiai)
