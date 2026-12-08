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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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


def bt_dang5_p2_b1_c5_ds7(self):
    # Dạng 5: Đánh giá tính đại diện của các phương pháp chọn mẫu trên tập tổng thể U
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([10, 20, 25])
        sample_size = 1000 // k
        groups = 10
        per_group = sample_size // groups

        noidungcauhoi = (
            "Cho một tập tổng thể $U$ gồm $1\\,000$ phần tử được đánh số thứ tự từ $1$ đến $1\\,000$. "
            "Người ta muốn chọn ra một mẫu gồm $%s$ phần tử để khảo sát một đặc tính chung của $U$.\\\\"
            "\\begin{center}"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]"
            "\\draw[line width=1pt] (0,0) rectangle (10,1.2);"
            "\\draw[line width=1pt] (2,0) -- (2,1.2) (4,0) -- (4,1.2) (6,0) -- (6,1.2) (8,0) -- (8,1.2);"
            "\\node at (1,0.6) {Nhóm $1$};"
            "\\node at (3,0.6) {Nhóm $2$};"
            "\\node at (5,0.6) {$\\dots$};"
            "\\node at (7,0.6) {Nhóm $9$};"
            "\\node at (9,0.6) {Nhóm $10$};"
            "\\end{tikzpicture}"
            "\\end{center}"
            "Xét tính đúng sai của các cách chọn mẫu sau về mặt đảm bảo tính ngẫu nhiên và đại diện:"
            % sample_size
        )

        nb_da_1_d = "\\True Chọn $%s$ phần tử đầu tiên có số thứ tự từ $1$ đến $%s$ không đảm bảo tính ngẫu nhiên cho toàn bộ tập $U$" % (sample_size, sample_size)
        nb_da_1_s = "Chọn $%s$ phần tử đầu tiên có số thứ tự từ $1$ đến $%s$ luôn đảm bảo tính đại diện cao nhất cho toàn bộ tập $U$" % (sample_size, sample_size)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = "Việc chỉ lấy các phần tử ở phần đầu danh sách (từ $1$ đến $%s$) bỏ qua hoàn toàn các phần tử ở phía sau nên không đảm bảo tính ngẫu nhiên và đại diện." % sample_size

        th_da_1_d = "\\True Chọn các phần tử có số thứ tự chia hết cho $%s$ (tức là $%s; %s; \\dots; 1\\,000$) là một phương pháp chọn mẫu rải đều và hợp lý" % (k, k, 2*k)
        th_da_1_s = "Chọn các phần tử có số thứ tự chia hết cho $%s$ chỉ thu được đúng $10$ phần tử nên không đủ kích thước mẫu" % k
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = "Số lượng phần tử từ $1$ đến $1\\,000$ chia hết cho $%s$ là $\\dfrac{1\\,000}{%s} = %s$ phần tử, phân bố đều trên toàn bộ tập $U$ nên phương pháp này hợp lý." % (k, k, sample_size)

        vd_da_1_d = "\\True Nếu tập $U$ gồm $10$ nhóm bằng nhau (mỗi nhóm $100$ phần tử có tính chất riêng biệt), chọn ngẫu nhiên $%s$ phần tử ở mỗi nhóm sẽ đảm bảo tính đại diện tốt hơn chọn cả $%s$ phần tử ở nhóm thứ nhất" % (per_group, sample_size)
        vd_da_1_s = "Nếu tập $U$ gồm $10$ nhóm bằng nhau (mỗi nhóm $100$ phần tử có tính chất riêng biệt), chọn cả $%s$ phần tử ở nhóm thứ nhất sẽ đảm bảo tính đại diện tốt hơn" % sample_size
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = "Chọn ngẫu nhiên $%s$ phần tử ở mỗi nhóm (tổng $10 \\cdot %s = %s$ phần tử) giúp mọi nhóm đặc thù đều có mặt trong mẫu, khắc phục được sự thiên lệch khi chỉ chọn nhóm đầu tiên." % (per_group, per_group, sample_size)

        vdc_da_1_d = "\\True Nếu chỉ chọn $1$ phần tử duy nhất từ tập $U$ thì kích thước mẫu quá nhỏ nên không đủ cơ sở kết luận đại diện cho cả $1\\,000$ phần tử"
        vdc_da_1_s = "Kích thước mẫu càng nhỏ thì tính đại diện của mẫu đối với tập tổng thể $U$ càng cao"
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = "Một phần tử đơn lẻ không thể phản ánh đặc điểm đa dạng của $1\\,000$ phần tử trong tổng thể $U$; mẫu cần đủ lớn và được chọn ngẫu nhiên mới đảm bảo tính đại diện."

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

        list_nb_1, list_nb_2 = [nb_da_1], [loigiai_nb_1]
        list_th_1, list_th_2 = [th_da_1], [loigiai_th_1]
        list_vd_1, list_vd_2 = [vd_da_1], [loigiai_vd_1]
        list_vdc_1, list_vdc_2 = [vdc_da_1], [loigiai_vdc_1]

        combined_nb = list(zip(list_nb_1, list_nb_2))
        combined_th = list(zip(list_th_1, list_th_2))
        combined_vd = list(zip(list_vd_1, list_vd_2))
        combined_vdc = list(zip(list_vdc_1, list_vdc_2))

        random.shuffle(combined_nb)
        random.shuffle(combined_th)
        random.shuffle(combined_vd)
        random.shuffle(combined_vdc)

        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

        content = (
            '\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(shuffled_answers_nb[0]) + '}\n' +
            '{' + str(shuffled_answers_th[0]) + '}\n' +
            '{' + str(shuffled_answers_vd[0]) + '}\n' +
            '{' + str(shuffled_answers_vdc[0]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
            '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
            '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
            '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n'
        )
        return content
