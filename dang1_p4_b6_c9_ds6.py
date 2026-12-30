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
def bt_dang1_p4_b6_c9_ds6(self):
    while True:
        n1 = random.choice([40, 50, 60])
        n2 = random.choice([80, 100, 120])
        k1 = random.randint(int(0.4 * n1), int(0.75 * n1))
        k2 = random.randint(int(0.4 * n2), int(0.75 * n2))
        f1, f2 = Fraction(k1, n1), Fraction(k2, n2)
        fp = Fraction(k1 + k2, n1 + n2)
        p1 = Decimal(k1 * 100) / Decimal(n1)
        p2 = Decimal(k2 * 100) / Decimal(n2)
        if f1 != f2 and ('.' not in format(p1.normalize(), 'f') or len(format(p1.normalize(), 'f').split('.')[1]) <= 1) and ('.' not in format(p2.normalize(), 'f') or len(format(p2.normalize(), 'f').split('.')[1]) <= 1):
            break
    s_f1 = '\\dfrac{%d}{%d}' % (f1.numerator, f1.denominator)
    s_f2 = '\\dfrac{%d}{%d}' % (f2.numerator, f2.denominator)
    s_fp = '\\dfrac{%d}{%d}' % (fp.numerator, fp.denominator)
    p1_s, p2_s = _fmt_dec(p1), _fmt_dec(p2)
    noidungcauhoi = (
        'Vuông gieo một đồng xu cân đối $%d$ lần và thấy có $%d$ lần xuất hiện mặt Sấp. '
        'Tròn lấy đồng xu đó gieo $%d$ lần và thấy có $%d$ lần xuất hiện mặt Sấp. '
        'Hai bạn tranh luận xem xác suất thực nghiệm của sự kiện mặt Sấp xuất hiện bằng bao nhiêu.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm của sự kiện trên trong thí nghiệm của Vuông và của Tròn (viết dưới dạng phân số tối giản và tỉ số phần trăm). Bạn nào nói đúng cho thí nghiệm của mình?\n'
        '\\item Nếu gộp kết quả của cả hai bạn thành $%d$ lần gieo thì xác suất thực nghiệm chung bằng bao nhiêu? Từ kết quả thực nghiệm trên, có thể khẳng định ở lần gieo tiếp theo chắc chắn ra mặt Sấp không? Giải thích.\n'
        '\\end{enumEX}'
    ) % (n1, k1, n2, k2, n1 + n2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xác suất thực nghiệm của sự kiện xuất hiện mặt Sấp:\\\\\n'
        '- Trong thí nghiệm của Vuông: $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        '- Trong thí nghiệm của Tròn: $\\dfrac{%d}{%d} = %s = %s\\%%$.\\\\\n'
        'Vì xác suất thực nghiệm phụ thuộc vào người thực hiện và số lần thực hiện thí nghiệm nên cả Vuông và Tròn đều tính đúng cho phép thử của mình.\n'
        '\\item Khi gộp cả hai thí nghiệm, tổng số lần gieo là $%d + %d = %d$ và số lần ra mặt Sấp là $%d + %d = %d$.\\\\\n'
        'Xác suất thực nghiệm chung là $\\dfrac{%d}{%d} = %s$.\\\\\n'
        'Không thể khẳng định lần gieo tiếp theo chắc chắn ra mặt Sấp vì mỗi lần gieo đồng xu đều là ngẫu nhiên.\n'
        '\\end{enumEX}'
    ) % (k1, n1, s_f1, p1_s, k2, n2, s_f2, p2_s, n1, n2, n1 + n2, k1, k2, k1 + k2, k1 + k2, n1 + n2, s_fp)
    return _p4_wrap(noidungcauhoi, loigiai)
