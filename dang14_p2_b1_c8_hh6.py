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

def bt_dang14_p2_b1_c8_hh6(self):
    m = random.choice([3, 4, 5])
    k = random.choice([2, 3, 4])
    inter_k = int(sp.binomial(k, 2))
    inter_mk = m * k
    total = inter_mk + inter_k
    on_k = m + (k - 1)
    noidungcauhoi = ('Trong mặt phẳng có $%d$ đường thẳng đôi một song song và $%d$ đường thẳng khác đôi một cắt nhau. Biết không có đường thẳng nào trong nhóm $%d$ đường thẳng sau song song với nhóm $%d$ đường thẳng đầu và không có ba đường thẳng nào cùng đi qua một điểm.' % (m, k, k, m))
    pair1 = (
        ('\\True Nhóm $%d$ đường thẳng song song không tạo ra giao điểm nào với nhau' % m,
         'Đúng. Hai đường thẳng bất kì trong nhóm $%d$ đường thẳng đều song song với nhau nên chúng có $0$ giao điểm.' % m),
        ('Nhóm $%d$ đường thẳng song song tạo với nhau $%d$ giao điểm' % (m, m - 1),
         'Sai. Các đường thẳng song song không có điểm chung nào nên tạo ra $0$ giao điểm.'),
    )
    pair2 = (
        ('\\True Nhóm $%d$ đường thẳng đôi một cắt nhau tạo với nhau $%d$ giao điểm và cắt nhóm $%d$ đường thẳng song song tại $%d$ giao điểm' % (k, inter_k, m, inter_mk),
         'Đúng. Trong nhóm $%d$ đường thẳng có $\\dfrac{%d \\cdot %d}{2} = %d$ giao điểm; mỗi đường thẳng trong nhóm này cắt cả $%d$ đường thẳng song song nên có thêm $%d \\cdot %d = %d$ giao điểm.' % (k, k, k - 1, inter_k, m, m, k, inter_mk)),
        ('Nhóm $%d$ đường thẳng cắt nhóm $%d$ đường thẳng song song tạo ra $%d$ giao điểm' % (k, m, m + k),
         'Sai. Mỗi đường thẳng trong $%d$ đường thẳng đều cắt $%d$ đường thẳng song song nên số giao điểm giữa hai nhóm là $%d \\cdot %d = %d$.' % (k, m, m, k, inter_mk)),
    )
    pair3 = (
        ('\\True Tổng số giao điểm có trên hình vẽ là $%d$ giao điểm' % total,
         'Đúng. Tổng số giao điểm phân biệt là $%d + %d = %d$ (giao điểm).' % (inter_mk, inter_k, total)),
        ('Tổng số giao điểm có trên hình vẽ là $%d$ giao điểm' % int(sp.binomial(m + k, 2)),
         'Sai. Kết quả $\\dfrac{%d \\cdot %d}{2} = %d$ chỉ đúng khi mọi cặp đường thẳng đều cắt nhau; ở đây phải trừ đi $\\dfrac{%d \\cdot %d}{2} = %d$ cặp song song, còn $%d$ giao điểm.' % (m + k, m + k - 1, int(sp.binomial(m + k, 2)), m, m - 1, int(sp.binomial(m, 2)), total)),
    )
    pair4 = (
        ('\\True Trên mỗi đường thẳng thuộc nhóm $%d$ đường thẳng sau có đúng $%d$ giao điểm' % (k, on_k),
         'Đúng. Mỗi đường thẳng thuộc nhóm này cắt $%d$ đường thẳng song song và $%d$ đường thẳng còn lại trong nhóm của nó nên có $%d + %d = %d$ giao điểm.' % (m, k - 1, m, k - 1, on_k)),
        ('Trên mỗi đường thẳng thuộc nhóm $%d$ đường thẳng sau có đúng $%d$ giao điểm' % (k, m),
         'Sai. Ngoài $%d$ giao điểm với nhóm đường thẳng song song, nó còn cắt $%d$ đường thẳng khác trong nhóm của nó, nên có $%d$ giao điểm.' % (m, k - 1, on_k)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
