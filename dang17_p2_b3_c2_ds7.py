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

def bt_dang17_p2_b3_c2_ds7(self):
    # Dạng 17: Ứng dụng thực tế - Sai số và dung sai trong sản xuất cơ khí
    d0 = Decimal(random.choice(["20.0", "25.0", "30.0", "40.0"]))
    tol = Decimal("0.05")
    d_min = d0 - tol
    t1 = d0 + Decimal("0.04")
    t2 = d0 - Decimal("0.07")
    t3 = d0 + Decimal("0.05")
    t4 = d0 - Decimal("0.02")

    def fmt(val):
        return str(val).replace(".", ",")

    noidungcauhoi = ("""Trên bản vẽ kĩ thuật của một chi tiết trục máy, đường kính tiêu chuẩn được ghi là $d = %s \\pm 0,05\\text{ mm}$ (nghĩa là đường kính thực tế $x$ của trục đạt chuẩn khi $|x - %s| \\le 0,05$). Một công nhân kiểm tra ngẫu nhiên $4$ trục máy có kết quả đo như bảng sau:
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|}
\\hline
\\textbf{Tên chi tiết} & Trục 1 & Trục 2 & Trục 3 & Trục 4 \\\\
\\hline
\\textbf{Đường kính đo được ($\\text{mm}$)} & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Xét tính đúng sai của các khẳng định sau:""" % (fmt(d0), fmt(d0), fmt(t1), fmt(t2), fmt(t3), fmt(t4)))

    nb_da_1_d = "\\True Đường kính nhỏ nhất cho phép của trục máy đạt chuẩn là $%s\\text{ mm}$" % (fmt(d_min))
    nb_da_1_s = "Đường kính nhỏ nhất cho phép của trục máy đạt chuẩn là $%s\\text{ mm}$" % (fmt(d0 - Decimal("0.5")))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ("""Điều kiện $|x - %s| \\le 0,05$ cho phép $x$ giảm tối đa $0,05\\text{ mm}$ so với chuẩn, nên đường kính nhỏ nhất là $%s - 0,05 = %s\\text{ mm}$.""" % (fmt(d0), fmt(d0), fmt(d_min)))

    th_da_1_d = "\\True Trục 2 bị loại vì sai lệch so với kích thước tiêu chuẩn vượt quá $0,05\\text{ mm}$"
    th_da_1_s = "Trục 2 đạt chuẩn vì $|%s - %s| < 0,05$" % (fmt(t2), fmt(d0))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ("""Với Trục 2, ta có $|%s - %s| = |-0,07| = 0,07 > 0,05$ nên Trục 2 không đạt chuẩn và bị loại.""" % (fmt(t2), fmt(d0)))

    vd_da_1_s = "\\True Trục 3 không đạt chuẩn vì bằng đúng giới hạn trên"
    vd_da_1_d = "Trục 3 đạt chuẩn vì $|%s - %s| = 0,05 \\le 0,05$" % (fmt(t3), fmt(d0))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ("""Với Trục 3, ta có $|%s - %s| = |0,05| = 0,05 \\le 0,05$ nên Trục 3 vẫn thỏa mãn điều kiện đạt chuẩn.""" % (fmt(t3), fmt(d0)))

    vdc_da_1_d = "\\True Trong $4$ trục máy được kiểm tra, có $3$ trục đạt tiêu chuẩn kĩ thuật"
    vdc_da_1_s = "Trong $4$ trục máy được kiểm tra, chỉ có $2$ trục đạt tiêu chuẩn kĩ thuật"
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ("""Ta có: Trục 1 ($|%s - %s| = 0,04 \\le 0,05$), Trục 3 ($0,05 \\le 0,05$), Trục 4 ($|%s - %s| = 0,02 \\le 0,05$) đều đạt chuẩn; chỉ có Trục 2 bị loại. Vậy có $3$ trục đạt tiêu chuẩn.""" % (fmt(t1), fmt(d0), fmt(t4), fmt(d0)))

    def count_true_answers(answers):
        return sum("\\True" in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
    random.shuffle(combined_nb)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)

    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    random.shuffle(combined_th)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)

    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    random.shuffle(combined_vd)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)

    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
    random.shuffle(combined_vdc)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ("\\begin{minipage}{\\textwidth} \n"
               "\\begin{ex}\n" + str(noidungcauhoi) + "\n"
               "\\choiceTFn \n"
               "{" + str(shuffled_answers_nb[0]) + "}\n"
               "{" + str(shuffled_answers_th[0]) + "}\n"
               "{" + str(shuffled_answers_vd[0]) + "}\n"
               "{" + str(shuffled_answers_vdc[0]) + "}\n"
               "\\loigiai{ \n"
               "\\begin{enumEX}[a)]{1} \n"
               "\\item " + str(shuffled_solutions_nb[0]) + "\n"
               "\\item " + str(shuffled_solutions_th[0]) + "\n"
               "\\item " + str(shuffled_solutions_vd[0]) + "\n"
               "\\item " + str(shuffled_solutions_vdc[0]) + "\n"
               "\\end{enumEX}} \n"
               "\\end{ex}\n \\end{minipage}\n\n")
    return content
