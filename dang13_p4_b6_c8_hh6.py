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


def bt_dang13_p4_b6_c8_hh6(self):
    # a:b:c:d chia het cho 180:
    r_set = random.choice([
        (1, 2, 3, 6),  # sum=12, unit=15 -> 15, 30, 45, 90 (co 1 goc vuong!)
        (1, 2, 2, 5),  # sum=10, unit=18 -> 18, 36, 36, 90 (co 1 goc vuong!)
        (1, 1, 2, 6),  # sum=10, unit=18 -> 18, 18, 36, 108 (co 1 goc tu!)
        (1, 2, 3, 9),  # sum=15, unit=12 -> 12, 24, 36, 108 (co 1 goc tu!)
        (1, 2, 4, 5),  # sum=12, unit=15 -> 15, 30, 60, 75 (ca 4 goc nhon!)
    ])
    a, b, c, d = r_set
    s = a + b + c + d
    unit = 180 // s
    g = [a * unit, b * unit, c * unit, d * unit]
    noidungcauhoi = (
        'Một góc bẹt có số đo $180^\\circ$ được chia thành bốn góc nhỏ hơn $\\widehat{G_1}, \\widehat{G_2}, \\widehat{G_3}, \\widehat{G_4}$ có số đo lần lượt tỉ lệ với $%d : %d : %d : %d$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo bằng độ của từng góc $\\widehat{G_1}, \\widehat{G_2}, \\widehat{G_3}, \\widehat{G_4}$.\n'
        '\\item Xác định loại góc của mỗi góc vừa tìm được (nhọn, vuông hay tù) và tính tổng số đo của các góc nhọn trong bốn góc đó.\n'
        '\\end{enumEX}'
    ) % (a, b, c, d)
    cls_lines = []
    nhon_vals = []
    for i, val in enumerate(g, 1):
        if val < 90:
            tp = 'góc nhọn'
            nhon_vals.append(val)
        elif val == 90:
            tp = 'góc vuông'
        else:
            tp = 'góc tù'
        cls_lines.append('$\\widehat{G_%d} = %d^\\circ$ (%s)' % (i, val, tp))
    sum_nhon_str = ' + '.join(['%d^\\circ' % x for x in nhon_vals])
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tổng số phần bằng nhau là: $%d + %d + %d + %d = %d$ (phần).\\\\\n'
        'Giá trị một phần bằng: $180^\\circ : %d = %d^\\circ$.\\\\\n'
        'Số đo bốn góc lần lượt là: $\\widehat{G_1} = %d^\\circ$, $\\widehat{G_2} = %d^\\circ$, $\\widehat{G_3} = %d^\\circ$, $\\widehat{G_4} = %d^\\circ$.\n'
        '\\item Phân loại: %s.\\\\\n'
        'Tổng số đo các góc nhọn là: $%s = %d^\\circ$.\n'
        '\\end{enumEX}'
    ) % (a, b, c, d, s, s, unit, g[0], g[1], g[2], g[3], '; '.join(cls_lines), sum_nhon_str, sum(nhon_vals))
    return _p4_wrap(noidungcauhoi, loigiai)
