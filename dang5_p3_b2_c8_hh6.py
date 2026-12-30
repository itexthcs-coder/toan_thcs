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
def bt_dang5_p3_b2_c8_hh6(self):
    n = random.choice([6, 7, 8, 9, 10, 11, 12, 13, 14, 15])
    total_rays = 2 * (n - 1)
    ans = int(sp.binomial(n, 3))
    kq_str = str(ans)
    noidungcauhoi = (
        'Trên đường thẳng $xy$, người ta lấy $n$ điểm phân biệt ($n \\ge 2$). Đếm tất cả các tia phân biệt nằm trên đường thẳng $xy$ mà mỗi tia có gốc là một trong $n$ điểm đó và đi qua ít nhất một điểm khác trong $n$ điểm đã cho, ta thu được đúng $%d$ tia. '
        'Hỏi từ $n$ điểm đã cho có tất cả bao nhiêu bộ ba điểm (không kể thứ tự hai điểm ngoài) sao cho có một điểm nằm giữa hai điểm còn lại?'
    ) % total_rays
    loigiai = (
        'Trong $n$ điểm phân biệt trên đường thẳng $xy$: hai điểm ngoài cùng mỗi điểm chỉ tạo ra $1$ tia đi qua ít nhất một điểm khác trong nhóm; $n - 2$ điểm nằm ở giữa mỗi điểm tạo ra $2$ tia đối nhau đều đi qua ít nhất một điểm khác trong nhóm.\\\\\n'
        'Do đó số tia thỏa mãn điều kiện là: $2 \\cdot 1 + 2(n - 2) = 2(n - 1)$.\\\\\n'
        'Theo đề bài, $2(n - 1) = %d \\Rightarrow n - 1 = %d \\Rightarrow n = %d$.\\\\\n'
        'Mỗi bộ ba điểm phân biệt được chọn từ $%d$ điểm thẳng hàng đều xác định duy nhất một điểm nằm giữa hai điểm còn lại.\\\\\n'
        'Vậy số bộ ba điểm thỏa mãn là: $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba).'
    ) % (total_rays, n - 1, n, n, n, n - 1, n - 2, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
