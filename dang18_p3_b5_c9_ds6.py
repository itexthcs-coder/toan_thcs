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
def bt_dang18_p3_b5_c9_ds6(self):
    outcomes = ['SS', 'SN', 'NS', 'NN']
    while True:
        a = random.choice([3, 4, 5])
        b = random.choice([1, 2])
        c = random.choice([1, 2])
        tu = [random.choice(outcomes) for _ in range(10)]
        qu = [random.choice(outcomes) for _ in range(10)]
        def score_of(seq):
            cnn = seq.count('NN')
            cmix = seq.count('SN') + seq.count('NS')
            css = seq.count('SS')
            return cnn, cmix, css, a * cnn + b * cmix - c * css
        tnn, tmix, tss, st = score_of(tu)
        qnn, qmix, qss, sq = score_of(qu)
        if st != sq and max(st, sq) > 0:
            win_name = 'Tú' if st > sq else 'Quân'
            win_score = max(st, sq)
            avg = Decimal(win_score) / Decimal(10)
            kq_str = _fmt_dec(avg)
            if avg <= Decimal('9.9') and len(kq_str) <= 4:
                break
    cols = ' & '.join(str(i) for i in range(1, 11))
    r_tu = ' & '.join(tu)
    r_qu = ' & '.join(qu)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|c|c|c|c|}\n'
        '\\hline\nLượt & %s \\\\\n\\hline\nTú & %s \\\\\n\\hline\nQuân & %s \\\\\n'
        '\\hline\n\\end{tabular}\n\\end{center}'
    ) % (cols, r_tu, r_qu)
    noidungcauhoi = (
        'Tú và Quân chơi trò tung đồng thời hai đồng xu cân đối trong $10$ lượt ($S$: sấp, $N$: ngửa). '
        'Quy ước: cả hai mặt đều Ngửa ($NN$) được cộng $%d$ điểm; một Sấp một Ngửa ($SN$ hoặc $NS$) được cộng $%d$ điểm; '
        'cả hai mặt đều Sấp ($SS$) bị trừ $%d$ điểm. Bảng kết quả $10$ lượt của hai bạn:\\\\\n%s\n'
        'Tính số điểm trung bình mỗi lượt của người thắng cuộc (viết gọn dưới dạng số thập phân dùng dấu phẩy nếu không nguyên).'
    ) % (a, b, c, tbl)
    loigiai = (
        'Tú có $%d$ lượt $NN$, $%d$ lượt một $S$ một $N$, $%d$ lượt $SS$, đạt: $%d \\cdot %d + %d \\cdot %d - %d \\cdot %d = %d$ (điểm).\\\\\n'
        'Quân có $%d$ lượt $NN$, $%d$ lượt một $S$ một $N$, $%d$ lượt $SS$, đạt: $%d \\cdot %d + %d \\cdot %d - %d \\cdot %d = %d$ (điểm).\\\\\n'
        'Vì $%d > %d$ (so sánh giữa hai bạn) nên %s thắng với $%d$ điểm.\\\\\n'
        'Số điểm trung bình mỗi lượt của %s là: $\\dfrac{%d}{10} = %s$ (điểm).'
    ) % (
        tnn, tmix, tss, tnn, a, tmix, b, tss, c, st,
        qnn, qmix, qss, qnn, a, qmix, b, qss, c, sq,
        max(st, sq), min(st, sq), win_name, win_score,
        win_name, win_score, kq_str
    )
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
