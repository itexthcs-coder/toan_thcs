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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang17_p2_b3_c3_hh7(self):
    # Dạng 17: Quy hoạch đường phố và ngã tư giao thông (Ứng dụng thực tế 2)
    g_tu = random.choice([115, 120, 125, 130, 135])
    g_nhon = 180 - g_tu

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (H1) at (0,2.4);\n'
        '\\coordinate (H2) at (6.2,2.4);\n'
        '\\coordinate (T1) at (0,0);\n'
        '\\coordinate (T2) at (6.2,0);\n'
        '\\coordinate (L1) at (1.5,3);\n'
        '\\coordinate (L2) at (4.5,-0.6);\n'
        '\\coordinate (A) at (intersection of H1--H2 and L1--L2);\n'
        '\\coordinate (B) at (intersection of T1--T2 and L1--L2);\n'
        '\\draw[line width=1pt] (H1)--(H2) node[right] {Đại lộ Hòa Bình};\n'
        '\\draw[line width=1pt] (T1)--(T2) node[right] {Đại lộ Thống Nhất};\n'
        '\\draw[line width=1pt] (L1)--(L2) node[below right] {Đường Lê Lợi};\n'
        '\\fill (A) circle (1pt) node[above right] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\node at (1.5,2.1) {$%s^\\circ$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % g_tu

    noidungcauhoi = (
        'Trên bản đồ quy hoạch một khu đô thị, hai đại lộ Hòa Bình và Thống Nhất được thiết kế song song với nhau. Đường Lê Lợi cắt đại lộ Hòa Bình tại ngã tư $A$ và cắt đại lộ Thống Nhất tại ngã tư $B$, tạo với đại lộ Hòa Bình một góc tù bằng $%s^\\circ$ (như hình vẽ). Một tuyến đường thẳng mang tên Nguyễn Trãi đi qua ngã tư $B$. Xét tính đúng sai của các khẳng định sau:\\\\\n%s'
        % (g_tu, tikz)
    )

    list_nb_da_1 = [
        '\\True Góc nhọn tạo bởi đường Lê Lợi và đại lộ Thống Nhất tại ngã tư $B$ có số đo là $%s^\\circ$' % g_nhon,
        'Góc nhọn tạo bởi đường Lê Lợi và đại lộ Thống Nhất tại ngã tư $B$ có số đo là $%s^\\circ$' % g_tu
    ]
    loigiai_nb_1 = (
        'Vì hai đại lộ Hòa Bình và Thống Nhất song song với nhau nên góc tù tại ngã tư $B$ so le trong với góc tù tại $A$ có số đo bằng $%s^\\circ$. Góc nhọn tại ngã tư $B$ kề bù với góc tù đó nên có số đo bằng $180^\\circ - %s^\\circ = %s^\\circ$.'
        % (g_tu, g_tu, g_nhon)
    )

    list_th_da_1 = [
        '\\True Nếu đường Nguyễn Trãi được quy hoạch song song với đại lộ Hòa Bình thì nó phải trùng với đại lộ Thống Nhất',
        'Có thể quy hoạch đường Nguyễn Trãi đi qua $B$, khác đại lộ Thống Nhất mà vẫn song song với đại lộ Hòa Bình'
    ]
    loigiai_th_1 = (
        'Theo tiên đề Euclid, qua điểm $B$ nằm ngoài đại lộ Hòa Bình chỉ có duy nhất một đường thẳng song song với đại lộ Hòa Bình. Vì đại lộ Thống Nhất đi qua $B$ và song song với đại lộ Hòa Bình nên đường Nguyễn Trãi nếu song song với đại lộ Hòa Bình thì bắt buộc phải trùng với đại lộ Thống Nhất.'
    )

    list_vd_da_1 = [
        '\\True Nếu đường Nguyễn Trãi vuông góc với đại lộ Thống Nhất tại $B$ thì đường Nguyễn Trãi cũng vuông góc với đại lộ Hòa Bình',
        'Nếu đường Nguyễn Trãi vuông góc với đại lộ Thống Nhất tại $B$ thì đường Nguyễn Trãi song song với đại lộ Hòa Bình'
    ]
    loigiai_vd_1 = (
        'Một đường thẳng vuông góc với một trong hai đường thẳng song song thì nó cũng vuông góc với đường thẳng kia. Do đó đường Nguyễn Trãi vuông góc với đại lộ Hòa Bình.'
    )

    list_vdc_da_1 = [
        '\\True Nếu đường Nguyễn Trãi không trùng với đại lộ Thống Nhất thì nó chắc chắn cắt đại lộ Hòa Bình',
        'Nếu đường Nguyễn Trãi không trùng với đại lộ Thống Nhất thì nó không bao giờ cắt đại lộ Hòa Bình'
    ]
    loigiai_vdc_1 = (
        'Vì qua $B$ chỉ có duy nhất đại lộ Thống Nhất song song với đại lộ Hòa Bình nên đường Nguyễn Trãi đi qua $B$ và không trùng đại lộ Thống Nhất sẽ không song song với đại lộ Hòa Bình, do đó nó chắc chắn cắt đại lộ Hòa Bình.'
    )

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
