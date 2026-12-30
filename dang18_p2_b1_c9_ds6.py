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


def bt_dang18_p2_b1_c9_ds6(self):
    c1 = random.randint(4, 9)
    c2 = random.randint(12, 18)
    c3 = random.randint(3, 6)
    c4 = random.randint(1, 3)
    tot = c1 + c2 + c3 + c4
    noidungcauhoi = (
        'Trong giờ Giáo dục công dân, lớp tiến hành phát phiếu hỏi khảo sát cách xử lí khi thấy bạn chưa trung thực và tổng hợp bằng vạch kiểm (mỗi gạch $/$ là $1$ bạn chọn) như bảng sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        'Nói với mọi người sự thật & %s \\\\\n'
        '\\hline\n'
        'Khuyên bạn tự nói ra sự thật & %s \\\\\n'
        '\\hline\n'
        'Không làm gì cả & %s \\\\\n'
        '\\hline\n'
        'Cách làm khác & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % ('/' * c1, '/' * c2, '/' * c3, '/' * c4)
    p1 = (
        ('\\True Lớp đã thu được phiếu trả lời của tất cả $%d$ học sinh' % tot,
         'Đúng. Đếm số vạch ở bốn dòng được $%d, %d, %d, %d$; tổng số là $%d + %d + %d + %d = %d$ (học sinh).' % (c1, c2, c3, c4, c1, c2, c3, c4, tot)),
        ('Tổng số học sinh tham gia khảo sát là $%d$ học sinh' % (tot - 2),
         'Sai. Tổng số vạch kiểm là $%d$.' % tot),
    )
    p2 = (
        ('\\True Cách xử lí "Khuyên bạn tự nói ra sự thật" được nhiều bạn chọn nhất ($%d$ bạn)' % c2,
         'Đúng. Số bạn chọn các phương án lần lượt là $%d, %d, %d, %d$; nhiều nhất là $%d$.' % (c1, c2, c3, c4, c2)),
        ('Cách xử lí "Nói với mọi người sự thật" được nhiều bạn chọn nhất',
         'Sai. Phương án đó có $%d$ bạn, ít hơn $%d$ bạn của phương án "Khuyên bạn tự nói ra sự thật".' % (c1, c2)),
    )
    p3 = (
        ('\\True Số bạn chọn "Khuyên bạn tự nói ra sự thật" nhiều hơn số bạn chọn "Nói với mọi người sự thật" là $%d$ bạn' % (c2 - c1),
         'Đúng. Hiệu số là $%d - %d = %d$ (bạn).' % (c2, c1, c2 - c1)),
        ('Không có học sinh nào chọn "Cách làm khác"',
         'Sai. Ở dòng "Cách làm khác" có $%d$ vạch (tức $%d$ học sinh).' % (c4, c4)),
    )
    p4 = (
        ('\\True Bảng trên sử dụng phương pháp lập phiếu hỏi để thu thập dữ liệu',
         'Đúng. Việc phát phiếu có các ô tích chọn rồi tổng hợp lại là phương pháp lập phiếu hỏi.'),
        ('Các phương án lựa chọn bằng chữ trong cột bên trái là các số liệu',
         'Sai. Nội dung các phương án là dữ liệu không phải là số; số lần chọn mới là số liệu.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
