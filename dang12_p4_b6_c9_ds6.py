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
def bt_dang12_p4_b6_c9_ds6(self):
    while True:
        draws = [random.randint(1, 6) for _ in range(20)]
        c6 = draws.count(6)
        k_pr = sum(1 for v in draws if v in (2, 3, 5))
        k_ev = sum(1 for v in draws if v % 2 == 0)
        rem = 20 - c6
        if 3 <= c6 <= 6 and 5 <= k_pr <= 13 and Fraction(k_pr, 20) != Fraction(k_pr, rem):
            break
    f_pr0, f_ev0, f_pr1 = Fraction(k_pr, 20), Fraction(k_ev, 20), Fraction(k_pr, rem)
    fmt = lambda f: ('\\dfrac{%d}{%d}' % (f.numerator, f.denominator), _fmt_dec(Decimal(f.numerator) / Decimal(f.denominator)))
    sf0, sd0 = fmt(f_pr0)
    sev, sev_d = fmt(f_ev0)
    sf1, sd1 = fmt(f_pr1)
    noidungcauhoi = (
        'Thực hiện $20$ lần rút ngẫu nhiên $1$ thẻ rồi trả lại hộp (các thẻ ghi số $1$ đến $6$) thu được dãy kết quả:\\\\\n'
        '$%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính xác suất thực nghiệm (dạng phân số tối giản và số thập phân) của sự kiện “Rút được thẻ số nguyên tố” và sự kiện “Rút được thẻ số chẵn” trên toàn bộ $20$ lần.\n'
        '\\item Giả sử phát hiện thẻ số $6$ bị lỗi nên loại bỏ toàn bộ $%d$ lượt rút được số $6$ khỏi thống kê. Tính lại xác suất thực nghiệm của sự kiện “Rút được thẻ số nguyên tố” trên các lượt còn lại và giải thích vì sao giá trị mới lại lớn hơn kết quả ở câu a?\n'
        '\\end{enumEX}'
    ) % ('; '.join(str(x) for x in draws), c6)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $20$ lần rút:\\\\\n'
        '- Các số nguyên tố ($2; 3; 5$) xuất hiện $%d$ lần, nên xác suất thực nghiệm là $\\dfrac{%d}{20} = %s = %s$.\\\\\n'
        '- Các số chẵn ($2; 4; 6$) xuất hiện $%d$ lần, nên xác suất thực nghiệm là $\\dfrac{%d}{20} = %s = %s$.\n'
        '\\item Khi bỏ $%d$ lượt số $6$ (không phải số nguyên tố), số lượt hợp lệ còn lại là $20 - %d = %d$, trong đó vẫn giữ nguyên $%d$ lần rút được số nguyên tố.\\\\\n'
        'Xác suất thực nghiệm mới là $\\dfrac{%d}{%d} = %s$.\\\\\n'
        'Vì tử số giữ nguyên ($%d$) mà mẫu số giảm (từ $20$ xuống $%d$) nên phân số mới lớn hơn ($%s > %s$).\n'
        '\\end{enumEX}'
    ) % (
        k_pr, k_pr, sf0, sd0,
        k_ev, k_ev, sev, sev_d,
        c6, c6, rem, k_pr,
        k_pr, rem, sf1,
        k_pr, rem, sf1, sf0
    )
    return _p4_wrap(noidungcauhoi, loigiai)
