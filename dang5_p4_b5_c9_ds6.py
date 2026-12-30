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
def bt_dang5_p4_b5_c9_ds6(self):
    while True:
        a, b, c = sorted(random.sample(range(1, 10), 3))
        na, nb, nc = random.choice([(2, 3, 5), (3, 4, 5), (2, 4, 6)])
        draws = [random.choice([b, c]) for _ in range(5)] + [random.choice([a, b, c])]
        random.shuffle(draws)
        # ensure b and c appear, or at least clean
        if b in draws and c in draws:
            break
    turns_b = [idx + 1 for idx, v in enumerate(draws) if v == b]
    turns_gec = [idx + 1 for idx, v in enumerate(draws) if v >= c]
    miss_num = a
    noidungcauhoi = (
        'Trong một hộp kín có $%d$ tấm thẻ giống nhau gồm $%d$ thẻ ghi số $%d$, $%d$ thẻ ghi số $%d$ và $%d$ thẻ ghi số $%d$. '
        'Yêu cầu $6$ lần lượt rút ngẫu nhiên $1$ thẻ, ghi lại số rồi trả lại thẻ vào hộp, thu được dãy kết quả: $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tập hợp các kết quả có thể về số ghi trên thẻ ở mỗi lần rút. Số lượng thẻ mỗi loại khác nhau có làm thay đổi số phần tử của tập kết quả có thể này không?\n'
        '\\item Trong $6$ lần rút trên, sự kiện “Rút được thẻ ghi số $%d$” và sự kiện “Rút được thẻ ghi số không nhỏ hơn $%d$” xảy ra ở những lần rút thứ mấy?\n'
        '\\item Giả sử trong $5$ lần rút đầu không có thẻ số $%d$ nào xuất hiện, liệu ở lần rút thứ $7$ ta có thể khẳng định “Không thể rút được thẻ số $%d$” hay không? Vì sao?\n'
        '\\end{enumEX}'
    ) % (na + nb + nc, na, a, nb, b, nc, c, '; '.join(str(x) for x in draws), b, c, miss_num, miss_num)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tập hợp các kết quả có thể về giá trị ghi trên thẻ ở mỗi lần rút là $\\{%d; %d; %d\\}$ (gồm $3$ kết quả phân biệt).\\\\\n'
        'Việc các số có số lượng bản sao khác nhau không làm thay đổi số kết quả giá trị có thể phân biệt (vẫn là $3$ giá trị).\n'
        '\\item Theo thứ tự từ lần $1$ đến lần $6$ trong dãy $%s$:\\\\\n'
        '- Sự kiện “Rút được thẻ ghi số $%d$” xảy ra ở các lần: %s.\\\\\n'
        '- Sự kiện “Rút được thẻ ghi số không nhỏ hơn $%d$” (tức số $%d$) xảy ra ở các lần: %s.\n'
        '\\item Không thể khẳng định như vậy. Sau mỗi lần rút ta đều trả lại thẻ vào hộp nên thẻ ghi số $%d$ vẫn luôn tồn tại trong hộp và hoàn toàn có thể xuất hiện ở lần rút thứ $7$.\n'
        '\\end{enumEX}'
    ) % (
        a, b, c,
        '; '.join(str(x) for x in draws),
        b, ', '.join('lần $%d$' % t for t in turns_b),
        c, c, ', '.join('lần $%d$' % t for t in turns_gec),
        miss_num
    )
    return _p4_wrap(noidungcauhoi, loigiai)
