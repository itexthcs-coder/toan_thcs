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
def bt_dang16_p3_b3_c8_hh6(self):
    n_islands = random.choice([7, 8, 9, 10])
    built = random.choice([2, 3])
    need_more = n_islands - 1 - built
    cost_10 = random.choice([4, 5, 6, 8, 12])
    if need_more * cost_10 >= 100:
        cost_10 = 5 if need_more * 5 < 100 else 4
    cost_d = Decimal(str(cost_10)) / Decimal('10')
    tot_cost_d = Decimal(str(need_more)) * cost_d
    kq_str = _fmt_dec(tot_cost_d)
    noidungcauhoi = (
        'Tại một vịnh biển có $%d$ hòn đảo. Người ta đã xây sẵn $%d$ cây cầu thẳng rời nhau (mỗi cây cầu chỉ nối trực tiếp $2$ đảo và các cây cầu này chưa tạo thành vòng khép kín nào). '
        'Biết chi phí xây mỗi cây cầu mới đều bằng $%s$ tỉ đồng. Hỏi cần tối thiểu thêm bao nhiêu tỉ đồng để xây đủ các cây cầu giúp đi lại được giữa tất cả $%d$ hòn đảo đó?'
    ) % (n_islands, built, _fmt_dec(cost_d), n_islands)
    loigiai = (
        'Để đi lại được giữa tất cả $%d$ hòn đảo qua các cây cầu với số cầu ít nhất, tổng số cây cầu tối thiểu phải có là: $%d - 1 = %d$ (cây cầu).\\\\\n'
        'Vì đã xây sẵn $%d$ cây cầu hợp lệ (không tạo vòng khép kín), nên số cây cầu tối thiểu cần xây thêm là: $%d - %d = %d$ (cây cầu).\\\\\n'
        'Vậy tổng chi phí tối thiểu cần thêm là: $%d \\cdot %s = %s$ (tỉ đồng).'
    ) % (n_islands, n_islands, n_islands - 1, built, n_islands - 1, built, need_more, need_more, _fmt_dec(cost_d), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
