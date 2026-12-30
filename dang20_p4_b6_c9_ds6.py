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
def bt_dang20_p4_b6_c9_ds6(self):
    while True:
        n1, n2 = random.choice([20, 25]), random.choice([20, 25])
        k1 = random.randint(int(0.5 * n1), n1 - 4)
        k2 = random.randint(int(0.5 * n2), n2 - 4)
        m = random.choice([15, 20, 25])
        r1, r2 = random.randint(4, m - 1), random.randint(4, m - 1)
        nt1, nt2 = n1 + m, n2 + m
        kt1, kt2 = k1 + r1, k2 + r2
        if Fraction(kt1, nt1) != Fraction(kt2, nt2) and nt1 in (40, 50) and nt2 in (40, 50):
            break
    fmt = lambda k, d: ('\\dfrac{%d}{%d}' % (Fraction(k, d).numerator, Fraction(k, d).denominator), _fmt_dec(Decimal(k * 100) / Decimal(d)))
    f1, p1 = fmt(k1, n1)
    f2, p2 = fmt(k2, n2)
    ft1, pt1 = fmt(kt1, nt1)
    ft2, pt2 = fmt(kt2, nt2)
    winner = 'Minh' if Fraction(kt1, nt1) > Fraction(kt2, nt2) else 'Nam'
    noidungcauhoi = (
        'Trong đợt tập sút luân lưu chuẩn bị cho hội khỏe Phù Đổng:\\\\\n'
        '- Trước buổi tổng kết: Minh sút $%d$ quả trúng lưới $%d$ quả; Nam sút $%d$ quả trúng lưới $%d$ quả.\\\\\n'
        '- Ở buổi tổng kết, mỗi bạn sút thêm $%d$ quả nữa thì Minh sút trúng thêm $%d$ quả và Nam sút trúng thêm $%d$ quả.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm sút trúng lưới của Minh và của Nam trước buổi tổng kết.\n'
        '\\item Tính xác suất thực nghiệm sút trúng lưới của mỗi bạn sau khi gộp cả buổi tổng kết. Bạn nào có xác suất thực nghiệm cao hơn?\n'
        '\\item Giải thích vì sao dù bạn %s có xác suất thực nghiệm cao hơn, nhưng ta vẫn không thể khẳng định quả sút tiếp theo của bạn đó chắc chắn sẽ trúng lưới.\n'
        '\\end{enumEX}'
    ) % (n1, k1, n2, k2, m, r1, r2, winner)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trước buổi tổng kết:\\\\\n'
        '- Xác suất thực nghiệm của Minh là $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Xác suất thực nghiệm của Nam là $\\dfrac{%d}{%d} = %s = %s\\%%$.\n'
        '\\item Sau khi gộp cả buổi tổng kết:\\\\\n'
        '- Minh sút $%d + %d = %d$ quả, trúng $%d + %d = %d$ quả, đạt xác suất $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Nam sút $%d + %d = %d$ quả, trúng $%d + %d = %d$ quả, đạt xác suất $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        'So sánh $%s\\%%$ và $%s\\%%$ thấy %s có xác suất thực nghiệm cao hơn.\n'
        '\\item Vì xác suất thực nghiệm được tính từ các lần sút đã diễn ra (và nhỏ hơn $100\\%%$), mỗi cú sút mới đều có thể trúng hoặc trượt, không thể dự đoán chắc chắn trước.\n'
        '\\end{enumEX}'
    ) % (
        k1, n1, f1, p1,
        k2, n2, f2, p2,
        n1, m, nt1, k1, r1, kt1, kt1, nt1, ft1, pt1,
        n2, m, nt2, k2, r2, kt2, kt2, nt2, ft2, pt2,
        pt1, pt2, winner
    )
    return _p4_wrap(noidungcauhoi, loigiai)
