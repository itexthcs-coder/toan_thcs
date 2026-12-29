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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang18_p2_b1_c8_hh6(self):
    m = random.choice([3, 4])
    n = random.choice([3, 4, 5])
    inter_mn = m * n
    inter_diag = m + n
    total = inter_mn + inter_diag
    par_pairs = int(sp.binomial(m, 2) + sp.binomial(n, 2))
    noidungcauhoi = ('Một khu đô thị được quy hoạch với $%d$ tuyến đường thẳng chạy song song theo hướng Đông – Tây và $%d$ tuyến đường thẳng khác chạy song song theo hướng Bắc – Nam (mỗi tuyến hướng Đông – Tây đều cắt mỗi tuyến hướng Bắc – Nam). Sau đó người ta mở thêm $1$ đại lộ thẳng cắt tất cả $%d$ tuyến đường trên tại các ngã tư hoàn toàn mới (không đi qua giao điểm nào có sẵn).' % (m, n, m + n))
    pair1 = (
        ('\\True Số ngã tư tạo bởi $%d$ tuyến đường Đông – Tây và $%d$ tuyến đường Bắc – Nam là $%d$ ngã tư' % (m, n, inter_mn),
         'Đúng. Mỗi tuyến đường trong $%d$ tuyến Đông – Tây cắt cả $%d$ tuyến Bắc – Nam, tạo thành $%d \\cdot %d = %d$ ngã tư.' % (m, n, m, n, inter_mn)),
        ('Số ngã tư tạo bởi $%d$ tuyến đường Đông – Tây và $%d$ tuyến đường Bắc – Nam là $%d$ ngã tư' % (m, n, m + n),
         'Sai. Phải lấy tích $%d \\cdot %d = %d$ ngã tư, không phải tổng $%d + %d$.' % (m, n, inter_mn, m, n)),
    )
    pair2 = (
        ('\\True Việc mở thêm đại lộ thẳng làm tăng thêm đúng $%d$ ngã tư mới' % inter_diag,
         'Đúng. Đại lộ cắt cả $%d$ tuyến Đông – Tây và $%d$ tuyến Bắc – Nam tại các điểm phân biệt nên tạo thêm $%d + %d = %d$ ngã tư mới.' % (m, n, m, n, inter_diag)),
        ('Việc mở thêm đại lộ thẳng làm tăng thêm $%d$ ngã tư mới' % (inter_diag + 1),
         'Sai. Đại lộ chỉ cắt $%d$ tuyến đường hiện có nên tăng thêm $%d$ ngã tư mới.' % (inter_diag, inter_diag)),
    )
    pair3 = (
        ('\\True Tổng số ngã tư trên toàn bộ bản quy hoạch (sau khi có thêm đại lộ) là $%d$ ngã tư' % total,
         'Đúng. Tổng số ngã tư là $%d + %d = %d$ (ngã tư).' % (inter_mn, inter_diag, total)),
        ('Tổng số ngã tư trên toàn bộ bản quy hoạch (sau khi có thêm đại lộ) là $%d$ ngã tư' % (total + 2),
         'Sai. Tổng số ngã tư phải là $%d \\cdot %d + (%d + %d) = %d$.' % (m, n, m, n, total)),
    )
    pair4 = (
        ('\\True Tổng số cặp tuyến đường song song với nhau trong khu đô thị là $%d$ cặp' % par_pairs,
         'Đúng. Trong $%d$ tuyến Đông – Tây có $\\dfrac{%d \\cdot %d}{2} = %d$ cặp song song; trong $%d$ tuyến Bắc – Nam có $\\dfrac{%d \\cdot %d}{2} = %d$ cặp song song; đại lộ không song song với tuyến nào. Tổng cộng có $%d$ cặp.' % (m, m, m - 1, int(sp.binomial(m, 2)), n, n, n - 1, int(sp.binomial(n, 2)), par_pairs)),
        ('Các tuyến đường theo hướng Đông – Tây đôi một cắt nhau' % (),
         'Sai. Theo quy hoạch, các tuyến đường theo hướng Đông – Tây chạy song song với nhau nên không cắt nhau.'),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
