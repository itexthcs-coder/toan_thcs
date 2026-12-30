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
def _disjoint_cnt_3(seq, ch):
    cnt = 0
    i = 0
    while i <= len(seq) - 3:
        if seq[i] == ch and seq[i + 1] == ch and seq[i + 2] == ch:
            cnt += 1
            i += 3
        else:
            i += 1
    return cnt

def bt_dang20_p4_b5_c9_ds6(self):
    while True:
        p = random.choice([2, 3])
        q = random.choice([1, 2])
        if p == q:
            continue
        mai = [random.choice(['S', 'N']) for _ in range(30)]
        linh = [random.choice(['S', 'N']) for _ in range(30)]
        mn, ms = _disjoint_cnt_3(mai, 'N'), _disjoint_cnt_3(mai, 'S')
        ln, ls = _disjoint_cnt_3(linh, 'N'), _disjoint_cnt_3(linh, 'S')
        sm = p * mn + q * ms
        sl = p * ln + q * ls
        if mn >= 2 and ln >= 2 and sm != sl:
            break
    win_ev = '“Mai thắng” xảy ra' if sm > sl else '“Linh thắng” xảy ra'
    noidungcauhoi = (
        'Mai và Linh cùng thực hiện trò chơi gieo một đồng xu cân đối liên tiếp $30$ lần và ghi lại dãy mặt xuất hiện ($S$: sấp, $N$: ngửa) như sau:\\\\\n'
        'Mai: \\texttt{%s}\\\\\n'
        'Linh: \\texttt{%s}\\\\\n'
        'Quy ước tính điểm từ trái sang phải (các cụm tách biệt, không chồng lấn lên nhau): mỗi cụm đúng $3$ lần liên tiếp ra mặt Ngửa ($NNN$) được $%d$ điểm; mỗi cụm đúng $3$ lần liên tiếp ra mặt Sấp ($SSS$) được $%d$ điểm. Ai nhiều điểm hơn là người thắng.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đếm số lần xuất hiện mặt Ngửa ($N$) và mặt Sấp ($S$) của mỗi bạn trong $30$ lần tung.\n'
        '\\item Tính số điểm của Mai và của Linh theo quy ước trên, rồi cho biết trong hai sự kiện “Mai thắng” và “Linh thắng”, sự kiện nào xảy ra.\n'
        '\\item Giải thích vì sao trước khi thực hiện $30$ lần tung, không bạn nào có thể khẳng định chắc chắn mình sẽ thắng.\n'
        '\\end{enumEX}'
    ) % (' '.join(mai), ' '.join(linh), p, q)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đếm trực tiếp trong $30$ lần tung:\\\\\n'
        '- Mai có $%d$ lần ra $N$ và $%d$ lần ra $S$.\\\\\n'
        '- Linh có $%d$ lần ra $N$ và $%d$ lần ra $S$.\n'
        '\\item Đếm các cụm $3$ kí tự giống nhau tách biệt từ trái sang phải:\\\\\n'
        '- Mai có $%d$ cụm $NNN$ và $%d$ cụm $SSS$, đạt tổng điểm: $%d \\cdot %d + %d \\cdot %d = %d$ (điểm).\\\\\n'
        '- Linh có $%d$ cụm $NNN$ và $%d$ cụm $SSS$, đạt tổng điểm: $%d \\cdot %d + %d \\cdot %d = %d$ (điểm).\\\\\n'
        'Vì $%d \\ne %d$ nên sự kiện %s.\n'
        '\\item Do mỗi lần gieo đồng xu là ngẫu nhiên, không thể dự đoán trước mặt xuất hiện ở từng lượt nên không thể biết trước dãy kết quả hay người thắng cuộc.\n'
        '\\end{enumEX}'
    ) % (
        mai.count('N'), mai.count('S'),
        linh.count('N'), linh.count('S'),
        mn, ms, mn, p, ms, q, sm,
        ln, ls, ln, p, ls, q, sl,
        sm, sl, win_ev
    )
    return _p4_wrap(noidungcauhoi, loigiai)
