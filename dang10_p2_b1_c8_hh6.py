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

def bt_dang10_p2_b1_c8_hh6(self):
    lines = random.sample(['a', 'b', 'c', 'd', 'm', 'n', 'p', 'q'], 4)
    la, lb, lc, ld = lines[0], lines[1], lines[2], lines[3]
    noidungcauhoi = ('Cho bốn đường thẳng phân biệt $%s, %s, %s, %s$ trong đó $%s // %s$, còn hai đường thẳng $%s$ và $%s$ cắt nhau và đều cắt cả hai đường thẳng $%s, %s$ tại các giao điểm phân biệt (không có ba đường thẳng nào cùng đi qua một điểm).' % (la, lb, lc, ld, la, lb, lc, ld, la, lb))
    pair1 = (
        ('\\True Số giao điểm của đường thẳng $%s$ với các đường thẳng còn lại là $2$ giao điểm' % la,
         'Đúng. Vì $%s // %s$ nên $%s$ không cắt $%s$; đường thẳng $%s$ chỉ cắt hai đường thẳng $%s$ và $%s$ tại $2$ giao điểm phân biệt.' % (la, lb, la, lb, la, lc, ld)),
        ('Số giao điểm của đường thẳng $%s$ với các đường thẳng còn lại là $3$ giao điểm' % la,
         'Sai. Vì $%s // %s$ nên $%s$ chỉ cắt $%s$ và $%s$, tức là có $2$ giao điểm trên $%s$.' % (la, lb, la, lc, ld, la)),
    )
    pair2 = (
        ('\\True Trên đường thẳng $%s$ có tất cả $3$ giao điểm với các đường thẳng còn lại' % lc,
         'Đúng. Đường thẳng $%s$ cắt cả $3$ đường thẳng $%s, %s, %s$ và không có ba đường thẳng nào đồng quy nên có đúng $3$ giao điểm trên $%s$.' % (lc, la, lb, ld, lc)),
        ('Trên đường thẳng $%s$ chỉ có $2$ giao điểm với các đường thẳng còn lại' % lc,
         'Sai. Đường thẳng $%s$ cắt lần lượt $%s$, $%s$ và $%s$ tại $3$ giao điểm phân biệt.' % (lc, la, lb, ld)),
    )
    pair3 = (
        ('\\True Tổng số giao điểm tạo thành bởi bốn đường thẳng đã cho là $5$ giao điểm' % (),
         'Đúng. Trong $6$ cặp đường thẳng, cặp $(%s, %s)$ song song ($0$ giao điểm), còn lại $5$ cặp $(%s, %s), (%s, %s), (%s, %s), (%s, %s), (%s, %s)$ đều cắt nhau tại $5$ giao điểm phân biệt.' % (la, lb, la, lc, la, ld, lb, lc, lb, ld, lc, ld)),
        ('Tổng số giao điểm tạo thành bởi bốn đường thẳng đã cho là $6$ giao điểm' % (),
         'Sai. Do $%s // %s$ nên mất đi $1$ giao điểm so với trường hợp cả $4$ đường thẳng đôi một cắt nhau, còn lại $6 - 1 = 5$ giao điểm.' % (la, lb)),
    )
    pair4 = (
        ('\\True Nếu vẽ thêm đường thẳng thứ năm song song với $%s$ và $%s$ thì số giao điểm tăng thêm đúng $2$ giao điểm' % (la, lb),
         'Đúng. Đường thẳng thứ năm song song với $%s$ và $%s$ nên không cắt $%s, %s$, mà chỉ cắt $%s$ và $%s$ tại $2$ giao điểm mới.' % (la, lb, la, lb, lc, ld)),
        ('Nếu vẽ thêm đường thẳng thứ năm song song với $%s$ và $%s$ thì số giao điểm tăng thêm $4$ giao điểm' % (la, lb),
         'Sai. Đường thẳng mới song song với $%s$ và $%s$ nên không cắt hai đường thẳng đó, chỉ cắt $%s$ và $%s$ nên chỉ thêm $2$ giao điểm.' % (la, lb, lc, ld)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
