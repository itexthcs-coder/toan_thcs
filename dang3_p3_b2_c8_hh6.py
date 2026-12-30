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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang3_p3_b2_c8_hh6(self):
    k = random.choice([3, 4, 5, 6, 7])
    m = random.choice([2, 3, 4, 5])
    rays_on_d = 2 * (k - 1)
    rays_d_to_out = k * m
    rays_from_out = m * (k + m - 1)
    ans = rays_on_d + rays_d_to_out + rays_from_out
    kq_str = str(ans)
    noidungcauhoi = (
        'Cho $%d$ điểm phân biệt, trong đó có đúng $%d$ điểm thẳng hàng cùng nằm trên đường thẳng $d$, và $%d$ điểm còn lại nằm ngoài đường thẳng $d$ sao cho không có ba điểm nào khác thẳng hàng. '
        'Hỏi có tất cả bao nhiêu tia phân biệt có gốc là một trong $%d$ điểm đã cho và đi qua ít nhất một điểm khác trong các điểm còn lại?'
    ) % (k + m, k, m, k + m)
    loigiai = (
        'Ta chia các tia cần đếm thành ba nhóm không trùng nhau:\\\\\n'
        '1. Các tia nằm trên đường thẳng $d$: Trong $%d$ điểm thẳng hàng trên $d$, hai điểm ngoài cùng mỗi điểm chỉ tạo ra $1$ tia hướng về phía các điểm còn lại trên $d$, còn $%d$ điểm ở giữa mỗi điểm tạo ra $2$ tia đối nhau trên $d$. Số tia nhóm này là: $2 \\cdot 1 + 2 \\cdot %d = %d$ (tia).\\\\\n'
        '2. Các tia có gốc nằm trên $d$ đi qua một điểm ngoài $d$: Vì ngoài $%d$ điểm trên $d$ không có ba điểm nào khác thẳng hàng, từ mỗi điểm trên $d$ nối tới $%d$ điểm ngoài $d$ cho $%d$ tia phân biệt. Số tia nhóm này là: $%d \\cdot %d = %d$ (tia).\\\\\n'
        '3. Các tia có gốc nằm ngoài $d$: Mỗi điểm trong $%d$ điểm ngoài $d$ nối tới $%d$ điểm còn lại đều cho các tia phân biệt. Số tia nhóm này là: $%d \\cdot %d = %d$ (tia).\\\\\n'
        'Vậy tổng số tia phân biệt thỏa mãn là: $%d + %d + %d = %d$ (tia).'
    ) % (k, k - 2, k - 2, rays_on_d, k, m, m, k, m, rays_d_to_out, m, k + m - 1, m, k + m - 1, rays_from_out, rays_on_d, rays_d_to_out, rays_from_out, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
