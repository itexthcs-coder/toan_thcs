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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang8_p4_b2_c8_hh6(self):
    n = random.choice([6, 7, 8, 9, 10, 11, 12])
    t_valid = 2 * n
    t_invalid = t_valid + random.choice([-1, 1, 3])
    pts_between_2nd = n - 2
    noidungcauhoi = (
        'Trên đường thẳng $xy$, bạn An và bạn Bình cùng lấy $n$ điểm phân biệt ($n \\ge 2$) và đếm tổng số tia phân biệt nằm trên đường thẳng $xy$ có gốc tại một trong $n$ điểm đó. '
        'Bạn An đếm được $%d$ tia, còn bạn Bình đếm được $%d$ tia.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao trên một đường thẳng, tổng số tia phân biệt có gốc tại $n$ điểm phân biệt luôn là một số chẵn. Từ đó cho biết kết quả của bạn nào chắc chắn sai và tìm số điểm $n$ theo kết quả đúng.\n'
        '\\item Với giá trị $n$ tìm được ở câu a, gọi $n$ điểm đó theo thứ tự từ trái sang phải là $A_1, A_2, \\dots, A_{%d}$. Có tất cả bao nhiêu cặp tia đối nhau và điểm $A_2$ nằm giữa bao nhiêu cặp hai điểm trong $n$ điểm đã cho?\n'
        '\\end{enumEX}'
    ) % (t_valid, t_invalid, n)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trên đường thẳng $xy$, mỗi điểm phân biệt đều chia đường thẳng thành hai tia đối nhau, nên tại mỗi điểm có đúng $2$ tia phân biệt.\\\\\n'
        'Hơn nữa, hai tia có gốc khác nhau thì luôn là hai tia khác nhau. Vì có $n$ điểm phân biệt nên tổng số tia phân biệt tạo thành là $2n$ (là một số chẵn).\\\\\n'
        'Vì $%d$ là số lẻ nên kết quả đếm của bạn Bình chắc chắn sai. Kết quả của bạn An là $%d$ (số chẵn) hợp lý, suy ra $2n = %d \\Rightarrow n = %d$.\n'
        '\\item Với $n = %d$ điểm:\n'
        '\\begin{itemize}\n'
        '\\item Mỗi điểm là gốc của đúng $1$ cặp tia đối nhau trên $xy$, nên có tất cả $%d$ cặp tia đối nhau.\n'
        '\\item Theo thứ tự từ trái sang phải, bên trái điểm $A_2$ chỉ có $1$ điểm ($A_1$), bên phải điểm $A_2$ có $%d - 2 = %d$ điểm ($A_3, \\dots, A_{%d}$).\\\\\n'
        'Do đó điểm $A_2$ nằm giữa đúng $1 \\cdot %d = %d$ (cặp hai điểm).\n'
        '\\end{itemize}\n'
        '\\end{enumEX}'
    ) % (t_invalid, t_valid, t_valid, n, n, n, n, pts_between_2nd, n, pts_between_2nd, pts_between_2nd)
    return _p4_wrap(noidungcauhoi, loigiai)
