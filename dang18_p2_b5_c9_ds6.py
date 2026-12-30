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

def bt_dang18_p2_b5_c9_ds6(self):
    while True:
        tu = [random.choice([0, 1]) for _ in range(10)]
        quan = [random.choice([0, 1]) for _ in range(10)]
        st, sq = sum(tu), sum(quan)
        if st != sq and 3 <= st <= 8 and 3 <= sq <= 8:
            break
    win_n = 'Tú' if st > sq else 'Quân'
    lose_n = 'Quân' if st > sq else 'Tú'
    noidungcauhoi = (
        'Tú và Quân chơi trò tung đồng thời hai đồng xu cân đối trong $10$ lượt. Luật chơi: nếu cả hai đồng xu cùng ra mặt Ngửa ($N$) thì được $1$ điểm, các trường hợp khác được $0$ điểm; sau $10$ lượt ai nhiều điểm hơn sẽ thắng. '
        'Bảng điểm của hai bạn qua $10$ lượt:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|c|c|c|c|}\n'
        '\\hline\n'
        'Lượt & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ & $7$ & $8$ & $9$ & $10$ \\\\\n'
        '\\hline\n'
        'Tú & $%s$ \\\\\n'
        '\\hline\n'
        'Quân & $%s$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % ('$ & $'.join(str(x) for x in tu), '$ & $'.join(str(x) for x in quan))
    p1 = (
        ('\\True Trong mỗi lượt tung đồng thời hai đồng xu, có $3$ trường hợp làm người chơi được $0$ điểm (hai mặt Sấp, hoặc một Sấp một Ngửa)',
         'Đúng. Các kết quả $(S; S), (S; N), (N; S)$ đều chỉ được $0$ điểm; chỉ $(N; N)$ được $1$ điểm.'),
        ('Trong mỗi lượt tung, nếu một đồng xu ra Sấp và một đồng xu ra Ngửa thì người chơi vẫn được $1$ điểm',
         'Sai. Luật chơi quy định cả hai đồng xu phải cùng ra Ngửa mới được $1$ điểm.'),
    )
    p2 = (
        ('\\True Tổng số điểm của Tú là $%d$ điểm, tổng số điểm của Quân là $%d$ điểm' % (st, sq),
         'Đúng. Cộng bảng điểm của Tú được $%d$ điểm, của Quân được $%d$ điểm.' % (st, sq)),
        ('Tổng số điểm của Tú là $%d$ điểm' % (st + 2),
         'Sai. Điểm đúng của Tú là $%d$ điểm.' % st),
    )
    p3 = (
        ('\\True Sự kiện ``%s thắng\'\' xảy ra và sự kiện ``%s thắng\'\' không xảy ra' % (win_n, lose_n),
         'Đúng. Vì $%d > %d$ nên %s thắng.' % (max(st, sq), min(st, sq), win_n)),
        ('Sự kiện ``%s thắng\'\' xảy ra' % lose_n,
         'Sai. %s có điểm cao hơn ($%d$ so với $%d$) nên %s mới là người thắng.' % (win_n, max(st, sq), min(st, sq), win_n)),
    )
    both_1 = sum(1 for a, b in zip(tu, quan) if a == 1 and b == 1)
    p4 = (
        ('\\True Có $%d$ lượt chơi mà cả hai bạn cùng đạt $1$ điểm' % both_1,
         'Đúng. Đếm số cột cả hai hàng đều bằng $1$ cho $%d$ lượt.' % both_1),
        ('Không có lượt nào hai bạn đạt điểm số giống nhau',
         'Sai. Hai bạn có những lượt cùng được $0$ điểm hoặc cùng được $1$ điểm.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
