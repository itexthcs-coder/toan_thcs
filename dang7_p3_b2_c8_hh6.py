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
def bt_dang7_p3_b2_c8_hh6(self):
    n = random.choice([4, 5, 6, 7, 8, 9, 10, 12, 15])
    total_names = n * (n + 1)
    distinct_rays = 2 * n
    ans = total_names - distinct_rays
    kq_str = str(ans)
    noidungcauhoi = (
        'Trên tia $Ox$, lấy $%d$ điểm phân biệt khác $O$ là $A_1, A_2, \\dots, A_{%d}$. '
        'Với hai điểm phân biệt bất kì $X, Y$ lấy từ $%d$ điểm gồm $O, A_1, \\dots, A_{%d}$, ta viết được tên một tia $XY$ (lấy $X$ làm gốc và đi qua $Y$). '
        'Hỏi hiệu giữa tổng số cách viết tên tia dạng $XY$ ($X \\ne Y$) và số lượng tia phân biệt thực sự mà các tên gọi đó biểu diễn là bao nhiêu?'
    ) % (n, n, n + 1, n)
    loigiai = (
        'Có $%d$ điểm nên số cách chọn cặp điểm có thứ tự $(X, Y)$ với $X \\ne Y$ để viết tên tia $XY$ là: $%d \\cdot %d = %d$ (tên gọi).\\\\\n'
        'Trong $%d$ điểm thẳng hàng trên tia $Ox$, điểm gốc $O$ và điểm ngoài cùng $A_{%d}$ mỗi điểm chỉ cho $1$ tia hướng về các điểm còn lại; $%d$ điểm ở giữa mỗi điểm tạo ra $2$ tia đối nhau.\\\\\n'
        'Do đó số tia phân biệt thực sự được tạo thành là: $2 \\cdot 1 + 2 \\cdot %d = %d$ (tia).\\\\\n'
        'Vậy hiệu cần tìm là: $%d - %d = %d$.'
    ) % (n + 1, n + 1, n, total_names, n + 1, n, n - 1, n - 1, distinct_rays, total_names, distinct_rays, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
