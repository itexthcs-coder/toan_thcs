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

def bt_dang8_p3_b4_c3_hh7(self):
    # Dạng 8: Vận dụng mở rộng định lí quan hệ vuông góc và song song cho họ nhiều đường thẳng
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    m = random.randint(3, 5)
    n = random.randint(2, 4)
    if dang == '1':
        so_cap_vg = m * n
        kq_str = str(so_cap_vg)
        ds_songsong = ", ".join(["d_{%d}" % i for i in range(1, m + 1)])
        ky_hieu_ss = " // ".join(["d_{%d}" % i for i in range(1, m + 1)])
        ds_vuonggoc = ", ".join(["d_{%d}" % i for i in range(m + 1, m + n + 1)])
        dk_vuonggoc = ", ".join(["d_{%d} \\perp d_1" % i for i in range(m + 1, m + n + 1)])

        bang_minh_hoa = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|c|}\n"
            "\\hline\n"
            "\\textbf{Nhóm đường thẳng} & \\textbf{Số lượng đường thẳng} \\\\ \n"
            "\\hline\n"
            "Nhóm song song ($%s$) & $%s$ \\\\ \n"
            "\\hline\n"
            "Nhóm vuông góc với $d_1$ ($%s$) & $%s$ \\\\ \n"
            "\\hline\n"
            "\\end{tabular}\n"
            "\\end{center}"
            % (ky_hieu_ss, m, ds_vuonggoc, n)
        )

        noidungcauhoi = (
            "Trên mặt phẳng vẽ $%s$ đường thẳng phân biệt gồm $%s$ và $%s$ thỏa mãn $%s$ và $%s$. "
            "Tổng số cặp đường thẳng vuông góc với nhau tạo thành từ các đường thẳng trên là bao nhiêu?\n%s"
            % (m + n, ds_songsong, ds_vuonggoc, ky_hieu_ss, dk_vuonggoc, bang_minh_hoa)
        )

        loigiai = (
            "Theo định lí một đường thẳng vuông góc với một trong hai đường thẳng song song thì nó cũng vuông góc với đường thẳng còn lại:\\\\*"
            "Vì mỗi đường thẳng trong nhóm $%s$ đường thẳng ($%s$) đều vuông góc với $d_1$, mà $%s$, nên mỗi đường thẳng này đều vuông góc với tất cả $%s$ đường thẳng trong nhóm song song.\\\\*"
            "Do đó, tổng số cặp đường thẳng vuông góc với nhau là $%s \\cdot %s = %s$ (cặp)."
            % (n, ds_vuonggoc, ky_hieu_ss, m, m, n, kq_str)
        )
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    else:
        so_cap_ss = m * (m - 1) // 2 + n * (n - 1) // 2
        kq_str = str(so_cap_ss)
        ds_songsong = ", ".join(["d_{%d}" % i for i in range(1, m + 1)])
        ky_hieu_ss = " // ".join(["d_{%d}" % i for i in range(1, m + 1)])
        ds_vuonggoc = ", ".join(["d_{%d}" % i for i in range(m + 1, m + n + 1)])
        dk_vuonggoc = ", ".join(["d_{%d} \\perp d_1" % i for i in range(m + 1, m + n + 1)])

        bang_minh_hoa = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|c|}\n"
            "\\hline\n"
            "\\textbf{Nhóm đường thẳng} & \\textbf{Số lượng đường thẳng} \\\\ \n"
            "\\hline\n"
            "Nhóm 1 ($%s$) & $%s$ \\\\ \n"
            "\\hline\n"
            "Nhóm 2 ($%s$) & $%s$ \\\\ \n"
            "\\hline\n"
            "\\end{tabular}\n"
            "\\end{center}"
            % (ky_hieu_ss, m, ds_vuonggoc, n)
        )

        noidungcauhoi = (
            "Trên mặt phẳng vẽ $%s$ đường thẳng phân biệt gồm $%s$ và $%s$ thỏa mãn $%s$ và $%s$. "
            "Tổng số cặp đường thẳng song song với nhau tạo thành từ các đường thẳng trên là bao nhiêu?\n%s"
            % (m + n, ds_songsong, ds_vuonggoc, ky_hieu_ss, dk_vuonggoc, bang_minh_hoa)
        )

        loigiai = (
            "Trong nhóm 1 có $%s$ đường thẳng đôi một song song với nhau nên số cặp đường thẳng song song trong nhóm này là $\\dfrac{%s \\cdot (%s - 1)}{2} = %s$ (cặp).\\\\*"
            "Theo định lí hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba thì chúng song song với nhau, $%s$ đường thẳng trong nhóm 2 cùng vuông góc với $d_1$ nên đôi một song song với nhau.\\\\*"
            "Số cặp đường thẳng song song trong nhóm 2 là $\\dfrac{%s \\cdot (%s - 1)}{2} = %s$ (cặp).\\\\*"
            "Vậy tổng số cặp đường thẳng song song là $%s + %s = %s$ (cặp)."
            % (m, m, m, m * (m - 1) // 2, n, n, n, n * (n - 1) // 2, m * (m - 1) // 2, n * (n - 1) // 2, kq_str)
        )
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
