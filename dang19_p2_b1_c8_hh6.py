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

def bt_dang19_p2_b1_c8_hh6(self):
    n = random.choice([6, 7, 8])
    k = random.choice([3, 4])
    offshore = n - k
    c_offshore = int(sp.binomial(offshore, 2))
    c_k = int(sp.binomial(k, 2))
    total = int(sp.binomial(n, 2) - sp.binomial(k, 2) + 1)
    noidungcauhoi = ('Trên bản đồ một vùng biển có $%d$ trạm quan trắc (xem như $%d$ điểm phân biệt). Trong đó có $%d$ trạm nằm dọc theo một đường bờ biển thẳng, còn $%d$ trạm ngoài khơi nằm rải rác sao cho không có ba trạm nào trong $%d$ trạm đã cho thẳng hàng (ngoài $%d$ trạm ven bờ). Người ta vạch các đường thẳng đi qua từng cặp trạm.' % (n, n, k, offshore, n, k))
    pair1 = (
        ('\\True Cả $%d$ trạm ven bờ chỉ xác định duy nhất $1$ đường thẳng' % k,
         'Đúng. Vì $%d$ trạm ven bờ cùng nằm trên một đường thẳng nên qua hai trạm bất kì trong số chúng đều cho cùng $1$ đường thẳng bờ biển.' % k),
        ('Qua $%d$ trạm ven bờ vẽ được tất cả $%d$ đường thẳng phân biệt' % (k, c_k),
         'Sai. Do $%d$ trạm ven bờ thẳng hàng nên chúng chỉ xác định duy nhất $1$ đường thẳng.' % k),
    )
    pair2 = (
        ('\\True Số đường thẳng nối từng cặp trong $%d$ trạm ngoài khơi là $%d$ đường thẳng' % (offshore, c_offshore),
         'Đúng. Trong $%d$ trạm ngoài khơi không có ba trạm nào thẳng hàng nên vẽ được $\\dfrac{%d \\cdot %d}{2} = %d$ đường thẳng.' % (offshore, offshore, offshore - 1, c_offshore)),
        ('Số đường thẳng nối từng cặp trong $%d$ trạm ngoài khơi là $%d$ đường thẳng' % (offshore, offshore * (offshore - 1)),
         'Sai. Mỗi đường thẳng nối hai trạm $A, B$ chỉ tính $1$ lần nên số đường thẳng là $\\dfrac{%d \\cdot %d}{2} = %d$.' % (offshore, offshore - 1, c_offshore)),
    )
    pair3 = (
        ('\\True Tổng số đường thẳng phân biệt vẽ được qua các cặp trạm là $%d$ đường thẳng' % total,
         'Đúng. Số đường thẳng gồm $1$ đường bờ biển, $%d$ đường nối hai trạm ngoài khơi và $%d \\cdot %d = %d$ đường nối trạm ven bờ với trạm ngoài khơi, tổng là $1 + %d + %d = %d$ (hoặc $\\dfrac{%d \\cdot %d}{2} - (%d - 1) = %d$).' % (c_offshore, k, offshore, k * offshore, c_offshore, k * offshore, total, n, n - 1, c_k, total)),
        ('Tổng số đường thẳng phân biệt vẽ được qua các cặp trạm là $%d$ đường thẳng' % int(sp.binomial(n, 2)),
         'Sai. Vì $%d$ trạm ven bờ thẳng hàng nên tổng số đường thẳng ít hơn $\\dfrac{%d \\cdot %d}{2} = %d$; kết quả đúng là $%d$.' % (k, n, n - 1, int(sp.binomial(n, 2)), total)),
    )
    pair4 = (
        ('\\True Từ một trạm ngoài khơi bất kì nối với hai trạm ven bờ khác nhau sẽ tạo ra hai đường thẳng cắt nhau tại chính trạm ngoài khơi đó' % (),
         'Đúng. Vì trạm ngoài khơi không nằm trên đường bờ biển nên nó không thẳng hàng với hai trạm ven bờ; hai đường thẳng này phân biệt và có điểm chung duy nhất là trạm ngoài khơi đó.'),
        ('Đường thẳng nối một trạm ngoài khơi với một trạm ven bờ có thể song song với đường bờ biển' % (),
         'Sai. Đường thẳng này đã có $1$ điểm chung với đường bờ biển (chính là trạm ven bờ đó), nên nó cắt đường bờ biển chứ không thể song song.'),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
