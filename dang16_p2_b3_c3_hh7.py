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

def bt_dang16_p2_b3_c3_hh7(self):
    # Dạng 16: Thiết kế cầu thang và tay vịn (Ứng dụng thực tế 1)
    g1 = random.choice([28, 30, 32, 35, 38])
    g2 = 90 - g1

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (S1L) at (0,0);\n'
        '\\coordinate (S1R) at (6.5,0);\n'
        '\\coordinate (S2L) at (0,2.6);\n'
        '\\coordinate (S2R) at (6.5,2.6);\n'
        '\\coordinate (A) at (1.2,0);\n'
        '\\coordinate (B) at (5.2,2.6);\n'
        '\\draw[line width=1pt] (S1L)--(S1R) node[right] {Sàn tầng 1};\n'
        '\\draw[line width=1pt] (S2L)--(S2R) node[right] {Sàn tầng 2};\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\draw[line width=1pt] (2.4,0)--(2.4,2.6);\n'
        '\\draw[line width=1pt] (3.8,0)--(3.8,2.6);\n'
        '\\draw[line width=1pt] (2.4,0.25)--(2.65,0.25)--(2.65,0);\n'
        '\\draw[line width=1pt] (3.8,0.25)--(4.05,0.25)--(4.05,0);\n'
        '\\fill (A) circle (1pt) node[below] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\node at (2.0,0.25) {$%s^\\circ$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % g1

    noidungcauhoi = (
        'Một cầu thang nối từ tầng $1$ lên tầng $2$ có mặt sàn tầng $1$ và mặt sàn tầng $2$ nằm trên hai đường thẳng song song với nhau. Thanh tay vịn cầu thang thẳng (đoạn $AB$), nghiêng một góc $%s^\\circ$ so với phương ngang của mặt sàn tầng $1$. Các thanh song tiện thẳng đứng vuông góc với mặt sàn tầng $1$ (như hình vẽ minh họa). Xét tính đúng sai của các khẳng định sau:\\\\\n%s'
        % (g1, tikz)
    )

    list_nb_da_1 = [
        '\\True Các thanh song tiện thẳng đứng cũng vuông góc với mặt sàn tầng $2$',
        'Các thanh song tiện thẳng đứng tạo với mặt sàn tầng $2$ một góc nhọn bằng $%s^\\circ$' % g1
    ]
    loigiai_nb_1 = (
        'Vì mặt sàn tầng $1$ và mặt sàn tầng $2$ song song với nhau, mà các thanh song tiện thẳng đứng vuông góc với mặt sàn tầng $1$ nên chúng cũng vuông góc với mặt sàn tầng $2$.'
    )

    list_th_da_1 = [
        '\\True Góc nhọn tạo bởi thanh tay vịn cầu thang và mặt sàn tầng $2$ có số đo bằng $%s^\\circ$' % g1,
        'Góc nhọn tạo bởi thanh tay vịn cầu thang và mặt sàn tầng $2$ có số đo bằng $%s^\\circ$' % g2
    ]
    loigiai_th_1 = (
        'Vì mặt sàn tầng $1$ và mặt sàn tầng $2$ song song với nhau nên góc nhọn tạo bởi thanh tay vịn $AB$ với mặt sàn tầng $2$ và với mặt sàn tầng $1$ là hai góc so le trong, do đó bằng nhau và bằng $%s^\\circ$.'
        % g1
    )

    list_vd_da_1 = [
        '\\True Góc nhọn tạo bởi thanh tay vịn cầu thang và một thanh song tiện thẳng đứng bằng $%s^\\circ$' % g2,
        'Góc nhọn tạo bởi thanh tay vịn cầu thang và một thanh song tiện thẳng đứng bằng $%s^\\circ$' % (g2 + 10)
    ]
    loigiai_vd_1 = (
        'Một thanh song tiện thẳng đứng vuông góc với mặt sàn tầng $1$ nên tạo với mặt sàn một góc $90^\\circ$. Khi đó góc nhọn tạo bởi thanh tay vịn và thanh song tiện bằng $90^\\circ - %s^\\circ = %s^\\circ$.'
        % (g1, g2)
    )

    list_vdc_da_1 = [
        '\\True Tất cả các thanh song tiện thẳng đứng đều song song với nhau',
        'Hai thanh song tiện thẳng đứng bất kỳ có thể cắt nhau tại một điểm'
    ]
    loigiai_vdc_1 = (
        'Vì các thanh song tiện thẳng đứng phân biệt cùng vuông góc với mặt sàn tầng $1$ nên chúng song song với nhau.'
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
